#!/bin/sh
# Runs all checks: verify_first.sh (34, about one minute), then verify_third.sh (17, about one minute); at the same time verify_general.sh (66, about three minutes). Exits nonzero on any failure.
# usage: sh verify.sh [python]   (needs numpy, scipy, sympy, mpmath)
PY=${1:-${PYTHON:-python3}}
case $PY in /*) ;; */*) PY=$PWD/$PY ;; esac   # a relative path must also work in the subfolders
cd "$(dirname "$0")" || exit 1
sh verify_general.sh "$PY" > /dev/null 2>&1 & B=$!; sh verify_first.sh "$PY" > /dev/null 2>&1; a=$?; sh verify_third.sh "$PY" > /dev/null 2>&1; c=$?; wait $B; b=$?
{ echo "== verify_first.sh"; cat verification_first.txt; echo "== verify_general.sh"; cat verification_general.txt; echo "== verify_third.sh"; cat verification_third.txt; } > verification.txt; rm -f verification_first.txt verification_general.txt verification_third.txt
p=$(grep -c '^ *PASS' verification.txt); f=$(grep -cE '^ *FAIL|Error' verification.txt)
if [ "$a" = 0 ] && [ "$b" = 0 ] && [ "$c" = 0 ] && [ "$f" = 0 ] && [ "$p" = 117 ]; then r="VERIFY OK"; else r="VERIFY FAILED"; fi
echo "$r: $p PASS, $f FAIL" >> verification.txt; cat verification.txt; [ "$r" = "VERIFY OK" ]
