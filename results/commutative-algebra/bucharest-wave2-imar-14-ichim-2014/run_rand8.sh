#!/bin/sh
# Replay: sh run_rand8.sh  (random families, n=8; seeds fixed)
cd "$(dirname "$0")"
for g in 0 1 2 3 4 9; do ./sdm rand 8 $g 200000 $((100+g)); done
./sdm climb 8 20000 7
