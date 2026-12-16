#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/check16.py && python3 -I code/twopart.py
