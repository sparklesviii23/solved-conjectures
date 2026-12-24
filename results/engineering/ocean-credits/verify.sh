#!/bin/bash
# Repeats all tests (about one minute).  Needs python3 with numpy, scipy, mpmath (PY=...).  "bash verify.sh ocean" also repeats the table of PROOF.md, section 8 (some minutes).
cd "$(dirname "$0")"; PY=${PY:-python3}; export OMP_NUM_THREADS=1; T=$(mktemp -d)
$PY test_theory.py > $T/1 2>&1 & $PY test_bounds.py > $T/2 2>&1 & $PY counter.py > $T/3 2>&1 & $PY atmosphere.py > $T/4 2>&1 &
for s in 1 2 3 4; do $PY test_random.py 150 $s > $T/5$s 2>&1 & done; wait
if [ "$1" = ocean ]; then for a in "1 24 OAE" "5 24 OAE" "10 24 OAE" "5 24 DOR" "10 24 DOR" "5 24 OAE 380" "10 24 OAE 550 share"; do $PY ocean.py $a > "$T/6${a// /_}" 2>&1 & done; wait; fi
cat $T/*; p=$(cat $T/* | grep -c 'PASS'); f=$(cat $T/* | grep -cE 'FAIL|Error|NOTE'); [ -d "$T" ] && rm -r "$T"; echo "verify: $p PASS lines, $f problems"; [ $f -eq 0 ]
