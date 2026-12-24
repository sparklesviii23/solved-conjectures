#!/bin/bash
# run.sh n d k M [tlimit]: build CNF (scratch), solve, extract, check, delete CNF. Appends to run.log
cd "$(dirname "$0")"
CAD=cadical
S=$TMPDIR mkdir -p $S parts
P=python3
n=$1; d=$2; k=$3; M=$4; T=${5:-1200}
info=$(./gen $n $d $k $M $S/r.cnf 2>&1 | tail -1)
st=$(date +%s); $CAD -q -t $T $S/r.cnf > $S/r.sol; rc=$?; el=$(( $(date +%s)-st ))
res="rc=$rc"
if [ $rc = 10 ]; then
  $P -I extract.py $n $M $S/r.sol $S/r.cnf.map parts/d${d}n${n}.txt >/dev/null
  res="SAT $($P -I check.py $n $d $k parts/d${d}n${n}.txt)"
elif [ $rc = 20 ]; then res="UNSAT (restricted to group M=$M)"; else res="UNKNOWN (limit ${T}s)"; fi
echo "n=$n d=$d k=$k M=$M | $info | ${el}s | $res" | tee -a run.log
rm -f $S/r.cnf $S/r.cnf.map $S/r.sol
