#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/lemma.py; python3 -I code/equiv.py; python3 -I code/deg10.py
