#!/bin/bash
# Recursion from SAT-found bases n0 = 4..9 (at the known value) and from the SAT partitions for n0 = 16, 19.
# Compare the claimed bound with ceil((n-1)/3) (n = 0,2 mod 3, known exact value) and ceil(n/3) (n = 1 mod 3).
cd "$(dirname "$0")"
P=python3
CAD=cadical
D=${TMPDIR:-/tmp}/srec; mkdir -p "$D"
for a in "4 1" "5 2" "6 2" "7 2" "8 3" "9 3" "16 6" "19 7"; do
  set -- $a
  if [ "$1" -le 9 ]; then
    $P -I gen_a.py $1 $2 0 $D/s.cnf >/dev/null; $CAD -q $D/s.cnf > $D/s.out
    $P -I extract.py $D/s.out $D/s.cnf.map $D/base$1.txt >/dev/null; B=$D/base$1.txt
  else B=part$1.txt; fi
  rm -f $D/c*.txt
  $P -I construct.py $B $1 $2 25 $D | while read -r l; do
    n=$(echo "$l" | sed 's/n=\([0-9]*\).*/\1/'); k=$(echo "$l" | sed 's/.*claimed_k=\([0-9]*\).*/\1/')
    echo "base $1: n=$n k=$k $(./check $n $k $D/c$n.txt | sed 's/.*=> //')"
  done
done
