#!/bin/sh
set -eu
cd "$(dirname "$0")"
cd code && python3 -I graph_check.py && python3 -I hyp.py 7 400 8
