#!/bin/sh
set -eu
cd "$(dirname "$0")"
sh ../qutrit-pure-opposite/replay.sh
python3 -IS constants.py
python3 -IS triples.py
python3 -IS scalar.py
