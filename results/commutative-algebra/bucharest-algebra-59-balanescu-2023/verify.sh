#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/lemma_check.py && python3 -I code/hd.py 16 && python3 -I code/fast.py 45
