#!/bin/sh
# Play Gordian Moon: fetches the engine (CLIo) once into .clio, then starts the game.
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
if command -v python3 >/dev/null 2>&1; then
    exec python3 "$here/play.py" "$@"
elif command -v python >/dev/null 2>&1; then
    exec python "$here/play.py" "$@"
fi
echo "Gordian Moon needs Python 3.8 or newer (python3)." >&2
exit 1
