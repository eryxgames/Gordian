#!/usr/bin/env python3
"""Play Gordian Moon.

    python play.py              play
    python play.py --check      look the game's files over
    python play.py --update     fetch the engine again, then play
    python play.py --engine PATH   use a CLIo you already have (or set GORDIAN_CLIO)

The game is this folder; the engine is CLIo (https://github.com/eryxgames/CLIo). The first time,
this fetches the engine named in engine.json into .clio/ beside this file - a folder git is told
to ignore - and after that it only starts the game. Nothing is installed anywhere else, and
nothing but Python (3.8 or newer) is needed.
"""
import io
import json
import os
import shutil
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.join(HERE, ".clio")


def say(text):
    sys.stderr.write(text + "\n")
    sys.stderr.flush()


def wanted():
    """What engine.json asks for: where CLIo is, which version, and a word its realms must have."""
    try:
        with open(os.path.join(HERE, "engine.json"), encoding="utf-8") as f:
            blob = json.load(f)
    except (OSError, ValueError):
        blob = {}
    return (str(blob.get("repo") or "https://github.com/eryxgames/CLIo").rstrip("/"),
            str(blob.get("ref") or "main"), str(blob.get("needs") or ""))


def fits(folder, needs):
    """Is there a CLIo in the folder, and is it new enough for this game?"""
    if not os.path.isfile(os.path.join(folder, "clio.py")):
        return False
    if not needs:
        return True
    parts = os.path.join(folder, "engine", "realms")       # CLIo's realms: one file once, a folder of parts now
    files = [os.path.join(folder, "engine", "realm.py")]
    if os.path.isdir(parts):
        files += [os.path.join(parts, name) for name in sorted(os.listdir(parts)) if name.endswith(".py")]
    for path in files:
        try:
            with open(path, encoding="utf-8") as f:
                if needs in f.read():
                    return True
        except OSError:
            pass
    return False


def clear(path):
    """A folder gone, whatever is in it. (What git writes is read-only, and Windows will not delete a
    read-only file until it is made writable; a folder left half there stops the next fetch.)"""
    import stat

    def again(func, where, _exc):
        for p in (os.path.dirname(where), where):
            try:
                os.chmod(p, stat.S_IRWXU)
            except OSError:
                pass
        func(where)
    if not os.path.lexists(path):
        return
    try:
        if sys.version_info >= (3, 12):
            shutil.rmtree(path, onexc=again)
        else:
            shutil.rmtree(path, onerror=again)
    except OSError:
        pass
    if os.path.lexists(path):                        # still there (a file in it is open somewhere): out of the way
        aside = "%s.old-%d" % (path, os.getpid())
        try:
            os.rename(path, aside)
        except OSError:
            raise OSError("the old engine in %s could not be removed: close what is using it, or delete "
                          "the .clio folder yourself, and run this again" % path)


def fetched(url):
    """What is at an address. By Python; and where Python does not trust the site's certificate (some
    Windows set-ups, some proxies), by the system's own curl, which asks the system."""
    from urllib.request import urlopen
    try:
        with urlopen(url, timeout=60) as r:
            return r.read()
    except Exception as first:
        curl = shutil.which("curl")
        if not curl or not url.startswith("https://"):
            raise
        try:
            return subprocess.check_output([curl, "-fsSL", "--max-time", "120", url], stderr=subprocess.DEVNULL)
        except Exception:
            raise first


def newest(repo, ref):
    """The commit a branch or tag stands at now, asked of GitHub: the site's zip of a branch can be
    some minutes behind a push, a commit's zip never is. The ref itself where it cannot be asked."""
    host = "https://github.com/"
    if not repo.startswith(host):
        return ref
    try:
        blob = json.loads(fetched("https://api.github.com/repos/%s/commits/%s" % (repo[len(host):], ref)).decode("utf-8"))
        sha = str(blob.get("sha") or "")
        return sha if len(sha) == 40 and all(c in "0123456789abcdef" for c in sha) else ref
    except Exception:
        return ref


def by_zip(repo, ref, target):
    """The engine as a zip from the repository's site: no git needed."""
    url = os.environ.get("GORDIAN_CLIO_ZIP") or "%s/archive/%s.zip" % (repo, newest(repo, ref))
    blob = fetched(url)
    tmp = target + ".part"
    clear(tmp)
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        top = {n.split("/")[0] for n in z.namelist() if n.strip("/")}
        for n in z.namelist():                       # nothing may land outside the folder
            if n.startswith("/") or ".." in n.replace("\\", "/").split("/"):
                raise ValueError("a strange path in the zip: %s" % n)
        z.extractall(tmp)
    inner = os.path.join(tmp, top.pop()) if len(top) == 1 else tmp
    clear(target)
    shutil.move(inner, target)
    clear(tmp)


def by_git(repo, ref, target):
    """The engine by git, where the zip could not be had."""
    tmp = target + ".part"                          # beside it first: the old one goes only when the new one is here
    clear(tmp)
    subprocess.check_call(["git", "clone", "--quiet", "--depth", "1", "--branch", ref, repo, tmp])
    clear(os.path.join(tmp, ".git"))                # a plain folder: not a repository in yours
    clear(target)
    shutil.move(tmp, target)


def engine(update=False, given=None):
    repo, ref, needs = wanted()
    given = given or os.environ.get("GORDIAN_CLIO")
    if given:
        given = os.path.abspath(os.path.expanduser(given))
        if not fits(given, needs):
            sys.exit("There is no CLIo this game can use in %s (it needs one whose realms have '%s')." % (given, needs))
        return given
    target = os.path.join(HOME, "".join(c if c.isalnum() or c in "._-" else "_" for c in ref))
    if update or not fits(target, needs):
        say("Fetching the engine (CLIo %s) into .clio/ - once." % ref)
        os.makedirs(HOME, exist_ok=True)
        try:
            by_zip(repo, ref, target)
        except Exception as zip_error:               # no network that way, a proxy, a private mirror...
            try:
                by_git(repo, ref, target)
            except Exception as git_error:
                sys.exit("The engine could not be fetched.\n  as a zip: %s\n  by git:   %s\n"
                         "Get CLIo yourself (%s) and run:  python play.py --engine PATH-TO-CLIo"
                         % (zip_error, git_error, repo))
        if not fits(target, needs):                  # the zip of a branch can lag a push: git has it as it is
            try:
                by_git(repo, ref, target)
            except Exception:
                pass
        if not fits(target, needs):
            sys.exit("CLIo %s was fetched, but it is older than this game needs (its realms lack '%s').\n"
                     "If CLIo was pushed a moment ago, its download may not have caught up: try again in a few minutes.\n"
                     "Or set a newer \"ref\" in engine.json, or use:  python play.py --engine PATH-TO-CLIo" % (ref, needs))
    return target


def main(argv):
    update = "--update" in argv
    argv = [a for a in argv if a != "--update"]
    given = None
    if "--engine" in argv:
        i = argv.index("--engine")
        if i + 1 >= len(argv):
            sys.exit("--engine wants the path of a CLIo folder.")
        given = argv[i + 1]
        del argv[i:i + 2]
    home = engine(update, given)
    return played([sys.executable, os.path.join(home, "clio.py"), HERE] + argv)


def played(command):
    """The game run to its end: what it exits with. Ctrl+C reaches the game as well as this launcher (they
    share the terminal), and it is the game's to answer - it puts the terminal back and leaves - so the
    launcher only waits for it, and says nothing."""
    try:
        game = subprocess.Popen(command)
    except KeyboardInterrupt:
        return 130
    while True:
        try:
            return game.wait()
        except KeyboardInterrupt:
            continue


if __name__ == "__main__":
    try:
        code = main(sys.argv[1:])
    except KeyboardInterrupt:                        # while the engine was being fetched: no traceback
        sys.stderr.write("\nStopped.\n")
        code = 130
    sys.exit(code)
