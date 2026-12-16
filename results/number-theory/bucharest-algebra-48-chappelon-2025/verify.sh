#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/check_leaf.py && cd code && python3 -I agg.py 47 8
