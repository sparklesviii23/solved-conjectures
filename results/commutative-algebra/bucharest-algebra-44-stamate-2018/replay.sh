#!/bin/sh
# replay.sh -- rebuild all evidence for ALGEBRA-44 (about 4 minutes, one job at a time).
# Large intermediate files are written to $TMPDIR and deleted at the end.
set -e
cd "$(dirname "$0")"
P=python3
T=${TMPDIR:-/tmp}/alg44.$$; mkdir -p $T
cc -O2 -o enum4 enum4.c && cc -O2 -o shape shape.c && cc -O2 -o check4 check4.c
echo "== census"; ./enum4 40 1 > e40.log; ./enum4 80 1 > e80.log; ./enum4 130 1 > $T/e130.log
grep -v '^NG' e80.log; grep -v '^NG' $T/e130.log
echo "== shapes (n4<=80)"; grep '^NG' e80.log | ./shape > $T/sh80.txt; $P -I canon.py $T/sh80.txt e80.log
echo "== type 2 families vs census (n4<=130)"; $P -I fam2.py $T/e130.log 130
echo "== type 3 families vs census (n4<=130)"; $P -I fam3.py $T/e130.log 130
echo "== parameter domains (candidate grids, gens<=80)"
$P -I t02gen.py 80 | ./check4 > t02chk.txt; $P -I ugen.py 80 | ./check4 > uchk.txt; $P -I vgen.py 80 | ./check4 > vchk.txt
$P -I domains.py; rm -f t02chk.txt uchk.txt vchk.txt
echo "== general F1 shape: NG iff exponent conditions (gens<=120)"; $P -I f1general.py 120
echo "== symbolic identities"; $P -I symcheck.py
echo "== predicted PF vs computed (gens<=100)"; $P -I pfcheck.py 100
echo "== Singular cross-check of Betti numbers (30 samples)"
$P -I sample.py > sample.txt
while read fam a b c d; do s=$(sh ../ALGEBRA-43/betti.sh $a $b $c $d | tr -d '\n'); o=$(echo "$a $b $c $d" | ./check4 | sed 's/.*B=\([0-9,]*\).*/\1/'); echo "$fam $a $b $c $d | Singular: $s | betti4: $o"; done < sample.txt
rm -f temp_MATRIX* e80.log; rm -rf $T
