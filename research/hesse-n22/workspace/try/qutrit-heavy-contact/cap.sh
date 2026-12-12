for r in .115 .12 .125 .13 .14 .15 .16 .18 .2; do
 CAP=$r SAVE=c$r python cap.py 2 2 .4 5 6 >c$r.log
 echo "$r $(grep margin c$r.log |tail -1)"
done
