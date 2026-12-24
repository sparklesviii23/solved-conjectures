#!/bin/bash
# runsym.sh n m k : SAT search for a reflection-invariant partition (gensym.c); decode + check if SAT. CNF deleted afterwards.
D=$(cd "$(dirname "$0")"; pwd); n=$1; m=$2; k=$3
T=${TMPDIR:-/tmp}/a31s_$$; mkdir -p $T
CAD=cadical
PY="python3 -I"
$D/gensym $n $m $k $T/f.cnf $T/f.map 2>&1
/usr/bin/time -l $CAD -q ${CADOPT} $T/f.cnf > $T/out.txt 2> $T/time.txt
grep -E "real|maximum resident" $T/time.txt | tr -s ' ' | head -2
res=$(grep '^s ' $T/out.txt); echo "sym n=$n m=$m k=$k result: $res"
if [ "$res" = "s SATISFIABLE" ]; then
  $PY $D/decsym.py $n $T/f.map $T/out.txt $D/parts/p_${n}_${m}_${k}.txt
  $D/check $n $m $k $D/parts/p_${n}_${m}_${k}.txt
fi
rm -rf $T
