#!/bin/bash
# run_gq.sh d q [seed] [maxsteps]: build the tight-case partition with gq (layer 1 + local search + matching) and pipe it
# straight into the independent checker (nothing stored). Appends one line to gq.log.
cd "$(dirname "$0")"
d=$1; q=$2; seed=${3:-1}; ms=${4:-100000000}; n=$(( d + q*(d+1) )); k=$(( d+q ))
st=$(date +%s)
res=$( { /usr/bin/time -l ./gq $d $q $seed $ms - 2> gq_${d}_${q}.err | ./check $n $d $k; } 2>&1 )
el=$(( $(date +%s)-st ))
mem=$(grep "maximum resident" gq_${d}_${q}.err | awk '{printf "%.2f GB", $1/1e9}')
info=$(grep -E "failures|matching" gq_${d}_${q}.err | tr '\n' ' ')
echo "gq d=$d q=$q seed=$seed | $res | $info | ${el}s, gq peak $mem" | tee -a gq.log
rm -f gq_${d}_${q}.err
