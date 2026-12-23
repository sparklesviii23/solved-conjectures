#!/bin/sh
# Runs all checks. Needs Python 3 with numpy, scipy, sympy, mpmath, matplotlib. Set PYTHON to choose the interpreter. Time: about 30 seconds.
cd "$(dirname "$0")" || exit 1; P=${PYTHON:-python3}; T=$(mktemp -d); i=0
for c in "check_algebra.py" "check_solvers.py" "check_identity.py" "check_dug.py" "check_edge.py" "check_circle.py radii" "check_circle.py threshold" "check_optimum.py"; do
  i=$((i+1)); (echo "== $c"; $P $c 2>&1 || echo "FAIL $c did not finish") > "$T/$i" &
done; wait
cat "$T"/* > verification.txt; $P figure.py || echo "FAIL figure" >> verification.txt
p=$(grep -c '^PASS' verification.txt); f=$(grep -c '^FAIL' verification.txt); if [ "$f" = 0 ] && [ "$p" = 23 ]; then r="VERIFY OK"; else r="VERIFY FAILED"; fi
echo "$r: $p PASS, $f FAIL" >> verification.txt; cat verification.txt; [ "$r" = "VERIFY OK" ]
