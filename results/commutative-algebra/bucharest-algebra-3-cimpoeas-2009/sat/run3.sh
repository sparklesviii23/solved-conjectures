#!/bin/bash
# run3.sh n d step [tlimit]: tight case with layer 1 fixed; SAT on the remainder; full partition checked by check.py
cd "$(dirname "$0")"
CAD=cadical
S=$TMPDIR mkdir -p $S parts
P=python3
n=$1; d=$2; step=$3; T=${4:-1200}; k=$(( (n-d)/(d+1) + d ))
./gen3 $n $d $k $step $S/c.cnf 2> $S/c.err; rc0=$?; info=$(tr '\n' ' ' < $S/c.err)
if [ $rc0 != 0 ] || grep -q uncoverable $S/c.err; then echo "L1 n=$n d=$d k=$k step=$step | $info | not solvable in this group" | tee -a run.log; rm -f $S/c.cnf $S/c.cnf.map; exit 1; fi
st=$(date +%s); $CAD -q -t $T $S/c.cnf > $S/c.sol; rc=$?; el=$(( $(date +%s)-st ))
if [ $rc = 10 ]; then
  $P -I full3.py $n $d $k $step $S/c.sol $S/c.cnf.map parts/L1_d${d}n${n}.txt >/dev/null
  res="SAT $($P -I check.py $n $d $k parts/L1_d${d}n${n}.txt)"
elif [ $rc = 20 ]; then res="UNSAT (layer 1 fixed, rotation step $step)"; else res="UNKNOWN (limit ${T}s, rc=$rc)"; fi
echo "L1 n=$n d=$d k=$k step=$step | $info | ${el}s | $res" | tee -a run.log
rm -f $S/c.cnf $S/c.cnf.map $S/c.sol
