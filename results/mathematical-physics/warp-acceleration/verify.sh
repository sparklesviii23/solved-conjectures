#!/bin/sh
# Runs all checks in parallel (about 20 s). Needs numpy, scipy, sympy. Set PY to choose the Python program.
cd "$(dirname "$0")" || exit 1
PY="${PY:-python3}"; D=$(mktemp -d); export OMP_NUM_THREADS=1
for t in exterior wall fuel accel stress sharp steer; do ( "$PY" test_$t.py > "$D/$t" 2>&1; echo "exit $?" >> "$D/$t" ) & done
wait; bad=0
for t in exterior wall fuel accel stress sharp steer; do echo "=== test_$t.py"; cat "$D/$t"; tail -1 "$D/$t" | grep -q '^exit 0$' || bad=$((bad+1)); done
echo "programs with problems: $bad"; exit $bad
