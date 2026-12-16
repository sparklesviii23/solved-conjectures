#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/gf_check.py 22 300
