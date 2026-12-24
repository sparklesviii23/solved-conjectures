#!/bin/bash
# run.sh d q : gen | chk for the tight case, with a memory watchdog (kills if any process > 4 GB RSS)
# and a 20-minute time limit. Appends the verdict to logs/gen_check.log.
D="$(cd "$(dirname "$0")" && pwd)"; cd "$D"
d=$1; q=$2; n=$(( d + q*(d+1) )); k=$(( d+q ))
start=$(date +%s)
( ./gen $d $q | ./chk $n $d $k ) > logs/tmp_${d}_${q}.out 2> logs/tmp_${d}_${q}.err &
pid=$!
peak=0
while kill -0 $pid 2>/dev/null; do
  for p in $(pgrep -f "^./gen $d $q") $(pgrep -f "^./chk $n $d $k"); do
    r=$(ps -o rss= -p $p 2>/dev/null | tr -d ' '); [ -n "$r" ] && [ "$r" -gt "$peak" ] && peak=$r
    if [ -n "$r" ] && [ "$r" -gt 4000000 ]; then pkill -f "^./gen $d $q"; pkill -f "^./chk $n $d $k"; echo "KILLED (memory)"; fi
  done
  now=$(date +%s); if [ $((now-start)) -gt 1200 ]; then pkill -f "^./gen $d $q"; pkill -f "^./chk $n $d $k"; echo "KILLED (time)"; fi
  sleep 2
done
end=$(date +%s)
line="$(cat logs/tmp_${d}_${q}.err) | $(cat logs/tmp_${d}_${q}.out) | time $((end-start)) s, peak RSS $((peak/1024)) MB"
echo "$line" | tee -a logs/gen_check.log
rm -f logs/tmp_${d}_${q}.out logs/tmp_${d}_${q}.err
