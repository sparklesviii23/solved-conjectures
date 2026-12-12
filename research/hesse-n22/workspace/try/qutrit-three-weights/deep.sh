for h in ".735 12 0" ".74 12 0" ".7325 10 0" ".7325 12 0" ".75 12 1"; do
 set -- $h
 name="d$1-$2-$3"
 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" python sdp.py 2 "$3" "$1" .4 "$2" 8 6 2 >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
