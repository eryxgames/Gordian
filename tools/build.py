#!/usr/bin/env python3
"""Build Gordian Moon for a release: the game with its engine inside, so nothing is fetched to play.

    python tools/build.py --engine PATH-TO-CLIo                    dist/gordian-moon-VERSION(.zip): needs Python 3.8+
    python tools/build.py --engine PATH --windows PYTHON-EMBED.zip   and dist/gordian-moon-VERSION-windows(.zip):
                                                                   Python is inside it (python.org's "embeddable package")

The version is game.json's. The engine goes to .clio/REF/ (REF from engine.json), where play.py looks for
it; what is left out of it are its tests, docs, own games and web pages. Each build is checked
(``--check``) with the engine that is in it before it is zipped. .github/workflows/release.yml runs this
for a tag and pushes the folders to itch.io with butler.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAME = ("play.py", "play.sh", "play.bat", "README.md", "engine.json", "game.json", "items.json", "realms.json",
        "scenes.json", "texts.json")
ENGINE = ("clio.py", "engine", "LICENSE", "NOTICE")          # what of CLIo a game needs to be played
LEFT_OUT = ("__pycache__", "web")                             # in the engine: caches, the editor's web pages
START = '@echo off\r\nrem Gordian Moon, with its own Python: nothing to install.\r\ncd /d "%~dp0"\r\n' \
        '"%~dp0python\\python.exe" "%~dp0play.py" %*\r\nif errorlevel 1 if not errorlevel 130 pause\r\n'


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return json.load(f)


def commit(folder):
    try:
        return subprocess.check_output(["git", "-C", folder, "rev-parse", "--short", "HEAD"],
                                       stderr=subprocess.DEVNULL).decode().strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def folder_of(target, engine, ref):
    """The game and its engine, laid out as play.py expects them."""
    if os.path.isdir(target):
        shutil.rmtree(target)
    os.makedirs(target)
    for name in GAME:
        shutil.copy2(os.path.join(HERE, name), os.path.join(target, name))
    home = os.path.join(target, ".clio", "".join(c if c.isalnum() or c in "._-" else "_" for c in ref))
    os.makedirs(home)
    for name in ENGINE:
        src = os.path.join(engine, name)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(home, name), ignore=shutil.ignore_patterns(*LEFT_OUT, "*.pyc"))
        elif os.path.isfile(src):
            shutil.copy2(src, os.path.join(home, name))
    version = read("game.json").get("version", "")
    with open(os.path.join(target, "VERSION.txt"), "w", encoding="utf-8") as f:
        f.write("Gordian Moon %s\nengine: CLIo %s\n" % (version, commit(engine) or "(a copy)"))
    return home


def checked(target):
    """The build looks its own files over with the engine that is in it."""
    done = subprocess.run([sys.executable, os.path.join(target, "play.py"), "--check"], capture_output=True, text=True)
    if done.returncode != 0 or "OK" not in done.stdout.splitlines()[-1:]:
        sys.exit("The build does not pass its own check:\n%s%s" % (done.stdout[-2000:], done.stderr[-2000:]))


def zipped(target):
    path = target + ".zip"
    if os.path.exists(path):
        os.remove(path)
    top = os.path.dirname(target)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for where, dirs, names in os.walk(target):
            dirs[:] = sorted(d for d in dirs if d != "__pycache__")
            for name in sorted(names):
                full = os.path.join(where, name)
                info = zipfile.ZipInfo.from_file(full, os.path.relpath(full, top).replace(os.sep, "/"))
                if name.endswith(".sh") or name == "play.py":      # (startable as they are, unzipped on Linux or a Mac)
                    info.external_attr = 0o100755 << 16
                with open(full, "rb") as f:
                    z.writestr(info, f.read(), zipfile.ZIP_DEFLATED)
    return path


def with_python(target, embed, home):
    """Windows: python.org's embeddable Python beside the game, told where the engine is, and a file to start it by."""
    into = os.path.join(target, "python")
    with zipfile.ZipFile(embed) as z:
        z.extractall(into)
    paths = [n for n in os.listdir(into) if n.endswith("._pth")]
    if not paths:
        sys.exit("%s is not python.org's embeddable package (it has no ._pth file)." % embed)
    engine = os.path.relpath(home, into).replace("/", "\\")
    with open(os.path.join(into, paths[0]), "a", encoding="utf-8") as f:   # (an embedded Python reads its paths here only)
        f.write("\n%s\n" % engine)
    with open(os.path.join(target, "Gordian Moon.bat"), "w", encoding="utf-8", newline="") as f:
        f.write(START)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--engine", required=True, help="a CLIo folder (the version this release is to ship with)")
    ap.add_argument("--windows", metavar="ZIP", help="python.org's Windows embeddable package: also build with Python inside")
    ap.add_argument("--out", default=os.path.join(HERE, "dist"))
    args = ap.parse_args(argv)
    engine = os.path.abspath(os.path.expanduser(args.engine))
    if not os.path.isfile(os.path.join(engine, "clio.py")):
        sys.exit("There is no CLIo in %s." % engine)
    version = str(read("game.json").get("version") or "0")
    ref = str(read("engine.json").get("ref") or "main")
    made = []
    plain = os.path.join(args.out, "gordian-moon-%s" % version)
    folder_of(plain, engine, ref)
    checked(plain)
    made.append(zipped(plain))
    if args.windows:
        win = plain + "-windows"
        home = folder_of(win, engine, ref)
        with_python(win, args.windows, home)
        made.append(zipped(win))
    for path in made:
        print("%s  %.1f MB" % (os.path.relpath(path, HERE), os.path.getsize(path) / 1e6))
    return 0


if __name__ == "__main__":
    sys.exit(main())
