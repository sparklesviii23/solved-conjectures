#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/k1.py 1500
