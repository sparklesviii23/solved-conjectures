#!/bin/bash
# Full replay for ALGEBRA-31 (log: logs/replay.log). The direct (17,4) search is not included (it does not finish
# within 25 min): CADOPT="-t 1400" ./run.sh 17 4 11 1
cd "$(dirname "$0")"
PY="python3 -I"
{
cc -O2 -o gen gen.c && cc -O2 -o check check.c && cc -O2 -o genglue genglue.c && cc -O2 -o gensym gensym.c
echo "== 1. Theorem A: facet certificates, and minimum facet size by brute force"
$PY facet_cert.py 80 12 | tail -1
$PY minfacet.py 20 | tail -1
echo "== 2. small SAT table (k = phi and phi+1)"
./table.sh
echo "== 3. stored SAT partitions, both checkers"
for f in parts/p_*.txt; do b=$(basename $f .txt); IFS=_ read x n m k <<< "$b"
  echo "$b: $(./check $n $m $k $f) | $($PY check2.py $n $m $k $f)"; done
echo "== 4. Lemma P_m: explicit path partitions, 2<=m<=7, 0<=N<=22"
./pathtest.sh 7 22
echo "== 5. Theorem C chains"
./verify_rec.sh
echo "== 6. Lemma G (gluing) demos with exact local tables"
for a in "13 3 tau_3.txt 4" "17 3 tau_3.txt 4" "16 4 tau_4.txt 5" "19 5 tau_5.txt 6" "17 4 tau_4.txt 5" "20 5 tau_5.txt 6"; do
  ./runglue.sh $a 2>&1 | grep -E "result|VALID"; done
echo "== 7. link bound examples (below the conjectured range)"
$PY linkbound.py 12 4 8 | head -6; $PY linkbound.py 14 5 9 | head -7
} 2>&1 | tee logs/replay.log
