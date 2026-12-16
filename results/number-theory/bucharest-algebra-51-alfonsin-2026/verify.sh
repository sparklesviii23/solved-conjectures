#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/verify.py && python3 -I code/delta.py 6
