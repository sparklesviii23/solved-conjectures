#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/check_hdepth.py code/realize_9.log && clang -O3 -o fv code/fv.c && ./fv 9
