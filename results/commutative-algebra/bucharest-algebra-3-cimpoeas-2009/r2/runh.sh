#!/bin/bash
# runh.sh d q P seed : hyb | chk with a memory watchdog (4 GB per process) and a 20-minute limit.
D="$(cd "$(dirname "$0")" && pwd)"; cd "$D"
d=$1; q=$2; P=$3; seed=${4:-1}; n=$(( d + q*(d+1) )); k=$(( d+q ))
start=$(date +%s)
( ./hyb $d $q $P $seed 2000000000 | ./chk $n $d $k ) > logs/tmph_${d}_${q}.out 2> logs/tmph_${d}_${q}.err &
pid=$!; peak=0
while kill -0 $pid 2>/dev/null; do
  for p in $(pgrep -f "^./hyb $d $q $P") $(pgrep -f "^./chk $n $d $k"); do
    r=$(ps -o rss= -p $p 2>/dev/null | tr -d ' '); [ -n "$r" ] && [ "$r" -gt "$peak" ] && peak=$r
    if [ -n "$r" ] && [ "$r" -gt 4000000 ]; then pkill -f "^./hyb $d $q $P"; pkill -f "^./chk $n $d $k"; echo "KILLED (memory)"; fi
  done
  now=$(date +%s); if [ $((now-start)) -gt 1200 ]; then pkill -f "^./hyb $d $q $P"; pkill -f "^./chk $n $d $k"; echo "KILLED (time)"; fi
  sleep 2
done
end=$(date +%s)
line="hyb d=$d q=$q P=$P seed=$seed: $(tr '\n' ';' < logs/tmph_${d}_${q}.err) | $(cat logs/tmph_${d}_${q}.out) | time $((end-start)) s, peak RSS $((peak/1024)) MB"
echo "$line" | tee -a logs/hyb_check.log
rm -f logs/tmph_${d}_${q}.out logs/tmph_${d}_${q}.err
