#!/bin/bash
# runglue.sh n m [tau_file [b]] : (block of b new vertices, default m+1; tau_file must be made with the same b) searches a path partition of P_{n-m-1} admissible for Lemma G with t = phi(n,m),
# glues it to a partition of D(n,m) and checks it with check.c. CNF in the temp dir, deleted afterwards.
D=$(cd "$(dirname "$0")"; pwd); n=$1; m=$2; TAU=${3:+$D/$3}; B=${4:-$((m+1))}; N=$((n-B)); t=$(( n+1 - (n+1)/(m+1) - (n+1+m)/(m+1) ))
T=${TMPDIR:-/tmp}/a31g_$$; mkdir -p $T
CAD=cadical
PY="python3 -I"
$D/genglue $N $m $t $T/f.cnf $T/f.map $TAU $B 2>&1 | grep -v "no admissible" | head -3
/usr/bin/time -l $CAD -q $T/f.cnf > $T/out.txt 2> $T/time.txt
grep -E "real|maximum resident" $T/time.txt | tr -s ' ' | head -2
res=$(grep '^s ' $T/out.txt); echo "glue n=$n m=$m path N=$N t=$t result: $res"
if [ "$res" = "s SATISFIABLE" ]; then
  $PY $D/decglue.py $T/f.map $T/out.txt $D/parts/g_${N}_${m}_${t}.txt
  $D/check $N $m 0 $D/parts/g_${N}_${m}_${t}.txt path | sed 's/^/path partition: /'
  $PY $D/construct.py glue $m $N $D/parts/g_${N}_${m}_${t}.txt $T/c.txt $TAU $B
  $D/check $n $m $t $T/c.txt
fi
rm -rf $T
