#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -IS ../qutrit-pure-volume-correlation/verify.py
python3 -IS audit.py
python3 -IS triples.py
python3 -IS scalar.py
