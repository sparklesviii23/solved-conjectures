#!/bin/bash
# Full replay for ALGEBRA-30 (about 1-2 minutes, peak memory about 2.2 GB in the n = 31 check).
set -e
cd "$(dirname "$0")"
P=python3
CAD=cadical
T=${TMPDIR:-/tmp}/alg30; mkdir -p "$T"
cc -O2 -o check check.c
echo "== 1. known values (sanity): expect SAT at ceil((n-1)/3), UNSAT one above"
./sanity.sh
echo "== 2. SAT search, n = 16 (k = 6) and n = 19 (k = 7)"
for n in 16 19; do k=$(( (n+2)/3 ))
  $P -I gen_a.py $n $k 1 $T/a_$n.cnf
  $CAD -q $T/a_$n.cnf > $T/a_$n.out || true
  head -1 $T/a_$n.out
  $P -I extract.py $T/a_$n.out $T/a_$n.cnf.map $T/part$n.txt
  ./check $n $k $T/part$n.txt; $P -I check2.py $n $k $T/part$n.txt
done
echo "== 3. stored partitions"
./check 10 4 ../p10.txt; ./check 16 6 part16.txt; ./check 19 7 part19.txt
$P -I check2.py 16 6 part16.txt; $P -I check2.py 19 7 part19.txt
echo "== 4. recursive construction from n = 10 (Theorem 2), checked up to n = 31"
mkdir -p $T/rec
$P -I construct.py ../p10.txt 10 4 31 $T/rec
for n in 13 16 19 22 25 28 31; do ./check $n $(( (n+2)/3 )) $T/rec/c$n.txt; done
for n in 13 16 19 22; do $P -I check2.py $n $(( (n+2)/3 )) $T/rec/c$n.txt; done
echo "== 5. recursion from other bases (sanity against known values)"
./sanity_rec.sh
