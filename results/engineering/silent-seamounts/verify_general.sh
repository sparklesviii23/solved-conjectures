#!/bin/sh
# Replays the checks for PROOF-GENERAL.md, nonlinear/NONLINEAR.md and radius/RADIUS.md, groups of parallel jobs.  usage: sh verify_general.sh [python]   (needs numpy, scipy, sympy, mpmath)
PY=${1:-python3}
case $PY in /*) ;; */*) PY=$PWD/$PY ;; esac   # a relative path must also work in the subfolders
cd "$(dirname "$0")" || exit 1; T=$(mktemp -d); export OMP_NUM_THREADS=1
j() { n=$1; shift; "$PY" "$@" > "$T/$n" 2>&1; }
j 1a check_control.py response & j 1b check_control.py gentle & j 1c check_control.py tides & j 2a check_shapes.py steep & j 2b check_shapes.py hill & wait
j 2c check_shapes.py small & j 3a check_friction.py 1 & j 3b check_friction.py 4 & j 5a check_two_tides_galerkin.py M2 & j 5b check_two_tides_galerkin.py S2 & wait
j 4a check_two_tides.py c & j 4b check_two_tides.py e & (cd nonlinear && "$PY" check_nonlinear.py > "$T/6" 2>&1) & wait
(cd radius && "$PY" check_radius.py > "$T/7" 2>&1; "$PY" check_parts.py > "$T/8" 2>&1)
cat "$T"/* > verification_general.txt; cat verification_general.txt; p=$(grep -c '^ *PASS' verification_general.txt); f=$(grep -cE '^ *FAIL|Error' verification_general.txt); rm -r "$T"
echo "$p PASS, $f FAIL"; [ "$f" = 0 ] && [ "$p" = "${EXPECT:-66}" ] && echo VERIFY OK || { echo VERIFY FAILED; exit 1; }
