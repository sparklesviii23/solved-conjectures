#!/bin/bash
# known values: sdepth(S/J_n) = ceil((n-1)/3) for n = 0,2 mod 3 (source Thm 1.9); expect SAT at that k, UNSAT at k+1
P=python3
CAD=cadical
for a in "8 3" "8 4" "9 3" "9 4" "11 4" "11 5" "12 4" "12 5" "10 5" "13 6"; do set -- $a; $P -I gen_a.py $1 $2 1 $TMPDIR/x.cnf >/dev/null; r=$($CAD -q $TMPDIR/x.cnf | head -1); echo "n=$1 k=$2 $r"; done
