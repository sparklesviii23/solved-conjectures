#!/bin/bash
# run.sh n m k sym : SAT search for a partition of D(n,m) (faces <= k) with tops exactly k; decode + check if SAT.
# CNF lives in the scratch dir and is deleted afterwards.
D=$(cd "$(dirname "$0")"; pwd); n=$1; m=$2; k=$3; sym=${4:-1}
T=${TMPDIR:-/tmp}/a31_$$; mkdir -p $T
CAD=cadical
PY="python3 -I"
$D/gen $n $m $k $sym $T/f.cnf $T/f.map 2>&1
/usr/bin/time -l $CAD -q ${CADOPT} $T/f.cnf > $T/out.txt 2> $T/time.txt; rc=$?
grep -E "real|maximum resident" $T/time.txt | tr -s ' ' | head -2
res=$(grep '^s ' $T/out.txt); echo "n=$n m=$m k=$k sym=$sym result: $res"
if [ "$res" = "s SATISFIABLE" ]; then
  $PY $D/decode.py $T/f.map $T/out.txt ${OUTDIR:-$D/parts}/p_${n}_${m}_${k}.txt
  $D/check $n $m $k ${OUTDIR:-$D/parts}/p_${n}_${m}_${k}.txt
fi
rm -rf $T
