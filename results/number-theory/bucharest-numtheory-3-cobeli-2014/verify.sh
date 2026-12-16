#!/bin/sh
set -eu
cd "$(dirname "$0")"
sh ../bucharest-b-cpz-2-cobeli-2015/code/run.sh && cd code && clang -O3 -o filt filt.c && ./filt 524289 > cand.txt && python3 -I wvals.py 524289
