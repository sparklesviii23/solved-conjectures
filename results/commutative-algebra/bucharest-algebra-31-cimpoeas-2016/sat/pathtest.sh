#!/bin/bash
# pathtest.sh MMAX NMAX : checks the explicit path partitions (Lemma P_m) for 2<=m<=MMAX, 0<=N<=NMAX
D=$(cd "$(dirname "$0")"; pwd); PY="python3 -I"
T=${TMPDIR:-/tmp}/a31p_$$; mkdir -p $T; bad=0; ok=0
for m in $(seq 2 $1); do for N in $(seq 0 $2); do
  $PY $D/construct.py path $m $N $T/pp.txt
  K=$(( N+1 - (N+1)/(m+1) - (N+1+m)/(m+1) ))
  out=$($D/check $N $m $K $T/pp.txt path)
  case "$out" in VALID*) ok=$((ok+1));; *) echo "m=$m N=$N $out"; bad=$((bad+1));; esac
done; done
echo "path partitions: VALID $ok, failures $bad"; rm -rf $T
