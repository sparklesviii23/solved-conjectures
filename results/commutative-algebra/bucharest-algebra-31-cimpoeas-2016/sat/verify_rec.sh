#!/bin/bash
# verify_rec.sh : Theorem C applied repeatedly to the SAT base partitions; every output checked by check.c
# (and check2.py for n <= 18). Log: logs/verify_rec.log
D=$(cd "$(dirname "$0")"; pwd); PY="python3 -I"
T=${TMPDIR:-/tmp}/a31r_$$; mkdir -p $T
run(){ m=$1; n=$2; k=$3; t=$4; K=$5
  N=$((n+t*(m+1)))
  $PY $D/construct.py step $m $n $D/parts/p_${n}_${m}_${k}.txt $T/c.txt $t
  echo "  check.c : $($D/check $N $m $K $T/c.txt)"
  if [ $N -le 18 ]; then echo "  check2.py: $($PY $D/check2.py $N $m $K $T/c.txt)"; fi
  if [ $N -le 17 ]; then mkdir -p $D/rec; cp $T/c.txt $D/rec/c_${N}_${m}.txt; fi; }
# conjecture residue d = 1 (target phi)
run 3 9 5 1 7;  run 3 9 5 2 9;  run 3 9 5 3 11
run 4 11 7 1 10; run 4 11 7 2 13
run 5 13 9 1 13; run 5 13 9 2 17
run 6 15 11 1 16; run 6 16 12 1 17
# residues where sdepth = psi = phi - 1 (consistency: Theorem C gives psi again)
run 3 14 7 1 9; run 3 14 7 2 11
# residues d = 0, m (phi = psi): bases n = 11 (m=3, d=3), n = 15 (m=4, d=0), n = 10 (m=4, d=0)
run 3 11 6 1 8; run 4 10 6 1 9; run 4 15 9 1 12
rm -rf $T
