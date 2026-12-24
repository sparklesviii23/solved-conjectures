#!/bin/bash
# sweep.sh d n1 n2 [tlimit]: for n = n1..n2 try the groups from groups.py until one gives a checked partition (run2.sh)
cd "$(dirname "$0")"; P=python3
d=$1; for n in $(seq $2 $3); do
  for g in $($P -I groups.py $n); do
    out=$(./run2.sh $n $d $g ${4:-300} 2>&1 | tail -1)
    if echo "$out" | grep -q "SAT VALID"; then echo "OK n=$n d=$d via $g"; break; fi
  done
done
