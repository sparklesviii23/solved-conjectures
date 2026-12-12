for v in .75 .745 .74 .735 .73; do
 SAVE=t$v python pilot.py $v .4 6 13 2 2 >t$v.log 2>&1
 echo "$v $(tail -1 t$v.log)"
done
