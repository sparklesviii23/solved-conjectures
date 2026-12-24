#!/bin/bash
# auto.sh n d [tlimit] [Mmin]: k = floor((n-d)/(d+1)) + d; try groups M = 1 (full n-cycle), n-1, ..., Mmin
# (gen's sym argument); skip M if some set has no admissible interval; stop at first SAT (checked).
cd "$(dirname "$0")"
CAD=cadical
S=$TMPDIR mkdir -p $S parts
P=python3
n=$1; d=$2; T=${3:-600}; Mmin=${4:-5}; k=$(( (n-d)/(d+1) + d ))
for M in 1 $(seq $((n-1)) -1 $Mmin); do
  ./gen $n $d $k $M $S/a.cnf 2> $S/a.err
  if grep -q uncoverable $S/a.err; then rm -f $S/a.cnf $S/a.cnf.map; continue; fi
  info=$(tail -1 $S/a.err)
  st=$(date +%s); $CAD -q -t $T $S/a.cnf > $S/a.sol; rc=$?; el=$(( $(date +%s)-st ))
  if [ $rc = 10 ]; then
    $P -I extract.py $n $M $S/a.sol $S/a.cnf.map parts/d${d}n${n}.txt >/dev/null
    echo "n=$n d=$d k=$k M=$M | $info | ${el}s | SAT $($P -I check.py $n $d $k parts/d${d}n${n}.txt)" | tee -a run.log
    rm -f $S/a.cnf $S/a.cnf.map $S/a.sol; exit 0
  fi
  echo "n=$n d=$d k=$k M=$M | $info | ${el}s | rc=$rc (20 = UNSAT within this group, 0 = limit)" | tee -a run.log
  rm -f $S/a.cnf $S/a.cnf.map $S/a.sol
done
echo "n=$n d=$d k=$k: no group gave SAT" | tee -a run.log
