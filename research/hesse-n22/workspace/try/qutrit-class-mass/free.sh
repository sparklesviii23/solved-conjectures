for h in ".24 .11 2" ".28 .14 2" ".333333 .16 3" ".39 .23 3" ".42 .25 4" ".12 .055 1"; do
 set -- $h
 RELAX=1 FREE=1 SAVE=free$1 python mass.py .4 .8 "$1" "$2" "$3" 5 418 5 >"free$1.log"
 echo "$h $(tail -1 free$1.log)"
done
