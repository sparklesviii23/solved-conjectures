#!/bin/sh
# Replays all numerical checks, four groups of parallel jobs.  usage: sh verify_first.sh [python]   (needs numpy and scipy; matplotlib only for figure.py)
PY=${1:-python3}; cd "$(dirname "$0")" || exit 1; T=$(mktemp -d); export OMP_NUM_THREADS=1
$PY check_theory.py > "$T/1" 2>&1 & $PY check_radiation.py changes > "$T/3c" 2>&1 & $PY check_modes.py 10 > "$T/4" 2>&1 &
for i in 0 1 2; do $PY check_radiation.py $i > "$T/3$i" 2>&1 & done; wait
for i in 3 4; do $PY check_radiation.py $i > "$T/3$i" 2>&1 & done; for i in 0 1 2 3; do $PY check_design.py $i > "$T/2$i" 2>&1 & done; wait
$PY check_design.py 4 > "$T/24" 2>&1 & for i in 0 1 2 4; do $PY check_galerkin.py $i > "$T/5$i" 2>&1 & done; wait
cat "$T"/* > verification_first.txt; cat verification_first.txt; p=$(grep -c '^PASS' verification_first.txt); f=$(grep -cE '^FAIL|Error' verification_first.txt); rm -r "$T"
echo "$p PASS, $f FAIL"; [ "$f" = 0 ] && [ "$p" = 34 ] && echo VERIFY OK || { echo VERIFY FAILED; exit 1; }
