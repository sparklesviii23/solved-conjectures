for v in .75 .745 .74 .735 .73 .725; do
 SAVE=v$1_$v python range.py "$v" .4 6 10 "$1" "$2" >v$1_$v.log
 echo "$v $(tail -1 v$1_$v.log)"
done
