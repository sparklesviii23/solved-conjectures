#!/bin/sh
# Runs all checks in parallel (about one minute). Needs numpy, scipy, sympy. Set PY to choose the Python program.
cd "$(dirname "$0")" || exit 1
PY="${PY:-python3}"; D=$(mktemp -d); export OMP_NUM_THREADS=2; L="a_identity b_gravity c_floors d_rays e_dynamics"
for t in $L; do ( "$PY" test_$t.py > "$D/$t" 2>&1; echo "exit $?" >> "$D/$t" ) & done
wait; bad=0
for t in $L; do echo "=== test_$t.py"; cat "$D/$t"; tail -1 "$D/$t" | grep -q '^exit 0$' || bad=$((bad+1)); done
echo "programs with problems: $bad"; exit $bad
