for h in "0.001 2.499" ".08 2.42" ".14 2.36" ".22 2.28" ".3 2.2"; do
 set -- $h
 CYCLE=1 SEED=0 FOCUS=1 SAVE=min$1 python nested.py $1 130 4 14 2 1 1 $2 .75 min >min$1.log 2>&1
 echo "$h $(tail -1 min$1.log)"
done
