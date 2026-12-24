#!/bin/sh
# Replay: sh run2.sh > logs/run2.log  (exhaustive symmetric classes, structured families, targeted and random n=8,9)
cd "$(dirname "$0")"
echo "== Z_8-invariant complexes (all)";  ./circ 8 cyc | ./sdm batch
echo "== Z_9-invariant complexes (all)";  ./circ 9 cyc | ./sdm batch
echo "== structured families + Alexander duals (families.py)"; ./sdm batch < logs/families.in
echo "== two-level Hall class (hall.py)"; cut -d'#' -f1 logs/hall.in | ./sdm batch
for g in 5 6 7 8; do echo "== n=8 targeted gen $g"; ./sdm rand 8 $g 100000 $((800+g)); done
for g in 0 1 2 3 4 5 6 7 8 9 10; do echo "== n=9 random gen $g"; ./sdm rand 9 $g 20000 $((900+g)); done
