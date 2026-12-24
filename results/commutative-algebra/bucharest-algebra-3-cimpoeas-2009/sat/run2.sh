#!/bin/bash
# run2.sh n d spec [tlimit] [k]: group from mkgroup.py spec; k defaults to floor((n-d)/(d+1))+d. Appends to run.log.
cd "$(dirname "$0")"
CAD=cadical
S=$TMPDIR mkdir -p $S parts groups
P=python3
n=$1; d=$2; spec=$3; T=${4:-1200}; k=${5:-$(( (n-d)/(d+1) + d ))}
gf=groups/n${n}_${spec//:/_}.txt; $P -I mkgroup.py $n $spec $gf
./gen2 $n $d $k $gf $S/b.cnf 2> $S/b.err; info=$(tail -1 $S/b.err)
if grep -q uncoverable $S/b.err; then echo "n=$n d=$d k=$k G=$spec | $info | uncoverable set (no invariant partition)" | tee -a run.log; rm -f $S/b.cnf $S/b.cnf.map; exit 1; fi
ls -la $S/b.cnf | awk '{print "cnf bytes",$5}'
st=$(date +%s); $CAD -q -t $T $S/b.cnf > $S/b.sol; rc=$?; el=$(( $(date +%s)-st ))
if [ $rc = 10 ]; then
  $P -I extract2.py $n $gf $S/b.sol $S/b.cnf.map parts/d${d}n${n}.txt >/dev/null
  res="SAT $($P -I check.py $n $d $k parts/d${d}n${n}.txt)"
elif [ $rc = 20 ]; then res="UNSAT within group $spec"; else res="UNKNOWN (limit ${T}s, rc=$rc)"; fi
echo "n=$n d=$d k=$k G=$spec | $info | ${el}s | $res" | tee -a run.log
rm -f $S/b.cnf $S/b.cnf.map $S/b.sol
