for r in .12 .14 .16 .18 .22 .26 .30; do
 SAVE=r$r python heavy.py $r .4 .4 5 418 5 >r$r.log
 echo "$r $(grep margin r$r.log |tail -1)"
done
