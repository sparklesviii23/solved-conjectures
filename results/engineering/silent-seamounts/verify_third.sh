#!/bin/sh
# Replays the checks for PROOF-THIRD.md, four parallel jobs, about one minute.  usage: sh verify_third.sh [python]   (needs numpy, scipy)
PY=${1:-python3}; cd "$(dirname "$0")" || exit 1; T=$(mktemp -d); export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
"$PY" check_third.py > "$T/1" 2>&1 & for i in 0 1 2; do "$PY" check_three_tides.py $i > "$T/2$i" 2>&1 & done; wait
cat "$T"/* > verification_third.txt; cat verification_third.txt; p=$(grep -c '^ *PASS' verification_third.txt); f=$(grep -cE '^ *FAIL|Error' verification_third.txt); rm -r "$T"
echo "$p PASS, $f FAIL"; [ "$f" = 0 ] && [ "$p" = 17 ] && echo VERIFY OK || { echo VERIFY FAILED; exit 1; }
