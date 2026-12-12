for h in "12 10 6 2 1 .75" "10 8 6 2 0 .70" "10 8 6 2 0 .65"; do
 set -- $h
 name="big$1-$2-$3-$6"
 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" python sdp.py 2 "$5" "$6" .4 "$1" "$2" "$3" "$4" >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
