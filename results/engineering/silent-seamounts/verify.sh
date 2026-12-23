#!/bin/sh
# Runs all checks: verify_first.sh (34, about one minute) and verify_general.sh (66, about three minutes), at the same time. Exits nonzero on any failure.
# usage: sh verify.sh [python]   (needs numpy, scipy, sympy, mpmath)
PY=${1:-${PYTHON:-python3}}; cd "$(dirname "$0")" || exit 1
sh verify_first.sh "$PY" > /dev/null 2>&1 & A=$!; sh verify_general.sh "$PY" > /dev/null 2>&1; b=$?; wait $A; a=$?
{ echo "== verify_first.sh"; cat verification_first.txt; echo "== verify_general.sh"; cat verification_general.txt; } > verification.txt; rm -f verification_first.txt verification_general.txt
p=$(grep -c '^ *PASS' verification.txt); f=$(grep -cE '^ *FAIL|Error' verification.txt)
if [ "$a" = 0 ] && [ "$b" = 0 ] && [ "$f" = 0 ] && [ "$p" = 100 ]; then r="VERIFY OK"; else r="VERIFY FAILED"; fi
echo "$r: $p PASS, $f FAIL" >> verification.txt; cat verification.txt; [ "$r" = "VERIFY OK" ]
