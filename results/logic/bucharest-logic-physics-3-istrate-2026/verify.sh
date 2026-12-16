#!/bin/sh
set -eu
cd "$(dirname "$0")"
cd code && python3 -I graph_check.py && python3 -I thm_check.py 11 3000 7 && python3 -I lc_big.py 1 4000 8 16 && python3 -I cstar.py 1 4000 14
