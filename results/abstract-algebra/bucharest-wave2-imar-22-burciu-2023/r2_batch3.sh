P=python3
rm -f L2.jsonl
for i in 0 1 2 3 4 5 6 7 8; do
 for X in "2,2,2,2" "4" "2*sqrt(2),2*sqrt(2)" "2,2,2*sqrt(2)"; do
  for g in 2 3; do
   echo "== file:L1.jsonl:$i X=$X Z/$g"; $P -I r2_design.py file:L1.jsonl:$i "$X" $g L2.jsonl 2>&1 | tail -2 | cut -c1-600
  done
 done
done
