#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/dela.py 5 2
