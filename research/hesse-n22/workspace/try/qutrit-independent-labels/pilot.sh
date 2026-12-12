for h in "3 4 .72" "4 3 .72" "5 3 .72" "4 4 .74" "4 4 .72" ;do
 set -- $h
 name="n$1-$2-$3"
 SAVE="$name" B=3 DYLIB=../qutrit-anchor-weights/scatter.dylib python run.py "$1" "$2" "$3" >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
