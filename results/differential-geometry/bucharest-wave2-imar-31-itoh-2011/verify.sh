#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/check_ON.py 1 && python3 -I code/lemma51_cex.py
