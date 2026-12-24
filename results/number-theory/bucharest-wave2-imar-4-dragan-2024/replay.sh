#!/bin/sh
# replay.sh [--hc] : rebuild tools and regenerate all logs in search/ (about 1 minute; --hc adds the 4.5-minute hill-climb sweep)
set -e
cd "$(dirname "$0")/search"
PY=python3
cc -O2 -o bow bow.c && cc -O2 -o sqbow sqbow.c -lm && cc -O2 -o hcbow hcbow.c
./run.sh "grid 3 3" "grid 5 5" "grid 7 7" "grid 9 9" "grid 2 12" "cycle 11" "cycle 12" "cycle 21" "cycle 22" "cube 4" "cube 6" "cube 7" \
  "linegrid 4 4" "linegrid 6 6" "linegrid 8 8" "subgrid 4 4" "subgrid 6 6" "linesubgrid 4 4" "linesubgrid 5 5" "rook 3 3" "rook 5 5" \
  "linecube 4" "hex 8 10" "tri 8 8" "king 8 8" "torus 8 8" "rr 60 3 1" "rr 120 3 1" "rr 200 3 2" > families.log
{ ./sqbow 2 4 d; ./sqbow 2 8 d; ./sqbow 3 6 d; ./sqbow 4 2 d; ./sqbow 8 2; } > sq.log
$PY -I cap.py > cap.log
: > rgg.log; for sd in 1 2 3; do $PY -I rgg.py 260 5 $sd 2>>rgg.log > g.tmp; ./bow < g.tmp >> rgg.log; done; rm -f g.tmp
[ "$1" = "--hc" ] && ./hc_run.sh
echo replay done
