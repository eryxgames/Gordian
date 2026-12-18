# Releasing Gordian Moon

## Once

1. Make the project on itch.io. Its address must match `ITCH_PROJECT` in
   `.github/workflows/release.yml` (now `eryxgames/gordian`): change one or the other.
2. On itch.io: Settings, API keys, generate a key. In this repository on GitHub: Settings, Secrets
   and variables, Actions, new secret `BUTLER_API_KEY` with that key. (CLIo's repository has the
   same secret for its own releases; secrets are per repository.)
3. The page: `itch/page.md` has the texts, `itch/cover.png` and `itch/screenshots/` the pictures.

## Each release

1. Set `"version"` in `game.json`, and add a `## VERSION` section to `CHANGELOG.md` (it becomes
   the release's notes).
2. For a release that stays as it was built, set `"ref"` in `engine.json` to a tag of CLIo, not a
   branch. (With `main`, the build takes CLIo as it is at that moment; the commit is written to
   `VERSION.txt` in the build.)
3. Tag and push: `git tag v0.20.0 && git push origin v0.20.0`. The workflow checks the tag against
   `game.json`, has the engine look the game over, builds, makes the GitHub release, and pushes
   to itch.io: channel `windows` (Python inside) and `win-linux-mac` (needs Python 3.8+).
4. On itch.io, the first time only: on each upload tick its platforms, and set the page public.

## By hand

```
python tools/build.py --engine ../CLIo
python tools/build.py --engine ../CLIo --windows python-3.12.8-embed-amd64.zip
butler push dist/gordian-moon-0.20.0 eryxgames/gordian:win-linux-mac --userversion 0.20.0
```

`dist/` is not kept in git. The Windows build wants python.org's "Windows embeddable package
(64-bit)"; the build adds the engine's folder to its `._pth` file and writes `Gordian Moon.bat`.

## Not there yet

- A build played in the browser. CLIo's web page plays its own games; packing one game from
  another folder for itch.io's "played in the browser" needs a small addition to CLIo.
- The Windows build has been put together here but not started on Windows.
