P=python3
for i in 0 1 2 3 4 5 6 7; do
 for g in 2 3; do
  for X in "2,2,2,2" "4" "2,2,2*sqrt(2)" "sqrt(8),sqrt(8)" "sqrt(2),sqrt(2),sqrt(2),sqrt(2),2,2"; do
   echo "== gen:1,1,1,1,2,2,2:$i X=$X Z/$g"; $P -I r2_design.py gen:1,1,1,1,2,2,2:$i "$X" $g 2>&1 | tail -2 | cut -c1-400
  done
 done
done
