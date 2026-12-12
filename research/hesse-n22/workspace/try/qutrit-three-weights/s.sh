for h in ".4 .75 1" ".4 .74 0" ".4 .725 0" ".65 .75 1" ".9 .75 1"; do
 set -- $h
 name="sp$1-$2-$3"
 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" python sdp.py 2 "$3" "$2" "$1" 10 8 6 2 >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
