#!/bin/bash
# Replay for ALGEBRA-2 (cycle-lemma decomposition of m^k).  About 5-10 minutes, peak about 1.5 GB.
set -u
D=$(cd "$(dirname "$0")" && pwd); cd $D
PY=python3
T=$TMPDIR mkdir -p $T
cc -O2 -o hschk hscheck.c && cc -O2 -o pairs pairs.c || exit 1
echo "== (1) cycle lemma: |G(u)| = d, K(u) in G(u), degree k -> k+1 bijection (lev1.py)"
$PY -I -c "exec(open('lev1.py').read()); main()"
echo "== (2) stage-0 cones pairwise disjoint (exact pair check)"
for kd in "1 2" "1 5" "1 8" "2 2" "2 3" "2 4" "2 5" "3 2" "3 3" "3 4" "4 2" "4 3" "5 2" "5 3" "6 2" "7 2" "8 2"; do ./pairs $kd; done
echo "== (3) Theorem B decomposition of the whole polynomial ring up to a degree (verify_dec.py)"
for a in "1 2 7" "1 3 7" "1 4 7" "2 2 8" "2 3 7" "3 2 8" "3 3 6" "4 2 8" "2 4 6" "5 2 8"; do $PY -I verify_dec.py $a; done
echo "== (4) HS certificates (hschk; orbit certificates expanded)"
for f in cert/hs_*.txt; do b=$(basename $f .txt); r=$(echo $b | sed 's/hs_r\([0-9]*\)_d.*/\1/'); d=$(echo $b | sed 's/.*_d\([0-9]*\).*/\1/');
  s=$(echo $b | grep -o '_s[0-9]*' | tr -d '_s'); ./hschk $r $d $f ${s:-0}; done
echo "== (5) end-to-end: build the decomposition of Theorem B and check it as an HVZ poset partition (../sat/check.py)"
for kd in "1 2" "1 3" "1 4" "1 5" "1 6" "1 7" "1 8" "2 2" "2 3" "2 4" "3 2" "3 3" "4 2" "5 2" "2 5"; do set -- $kd; n=$(( ($1+1)*($2-1)+1 ));
  $PY -I build.py $1 $2 $T/alg2_b.txt && $PY -I ../sat/check.py $n $1 $2 $T/alg2_b.txt; done
rm -f $T/alg2_b.txt hschk pairs
