#!/bin/sh
# B-BC-4 replay. Needs mpmath for alpha.py, rigorous.py, remark35.py:
#   PY=/path/to/python-with-mpmath sh verify.sh
set -e
cd "$(dirname "$0")"
PY=${PY:-python3}
echo '== 1. 3-term formula vs definition (1.1)-(1.2), n <= 40 (exact integers)'
$PY formula_check.py 40 | tail -1
echo '== 2. alpha, y*, kappa, c (60 digits) and comparison with the crossing table'
$PY alpha.py
echo '== 3. interval-arithmetic bounds: (F), (I) for n >= N0 and the 0.2-window for n >= N0prime'
$PY rigorous.py
echo '== 4. exact check 2 <= n <= 2000'
$PY smalln.py 2000 | tail -1
echo '== 5. definition-based hdepth (n <= 40) agrees with smalln'
$PY -c "
a=dict(l.split() for l in open('formula_hdepth.txt'))
b={l.split()[0]:l.split()[1] for l in open('smalln_hdepth.txt')}
bad=[n for n in a if a[n]!=b[n]]
print('compared', len(a), 'values, mismatches', bad); assert not bad"
echo '== 6. Remark 3.5 (heuristic theta(t) and exact hdepth samples)'
$PY remark35.py
echo 'verify.sh: ALL OK'
