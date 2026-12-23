#!/bin/bash
# Runs all certificates in parallel (under one minute). Usage: PYTHON=/path/to/python ./verify.sh   (needs numpy, scipy, sympy, mpmath)
cd "$(dirname "$0")"; PY=${PYTHON:-python3}; export OMP_NUM_THREADS=1; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
for c in 0.1 0.5 1 1.5 2 2.8; do $PY check_identity.py $c > "$T/1_identity_$c" 2>&1 & done
for s in 2_steps 3_edges 4_orbits 5_control; do $PY check_${s#*_}.py > "$T/$s" 2>&1 & done
wait
cat "$T"/* | tee verification.txt; p=$(grep -c '^PASS' verification.txt); f=$(grep -c '^FAIL\|Error\|Traceback' verification.txt)
if [ "$f" = 0 ] && [ "$p" = 26 ]; then echo "VERIFY OK: $p PASS, 0 FAIL" | tee -a verification.txt; else echo "VERIFY FAILED: $p PASS, $f problems" | tee -a verification.txt; exit 1; fi
