for h in ".73 0" ".735 0" ".73 1" ".735 1" ".7375 0" ".74 1"; do
 set -- $h
 name="t$1-$2"
 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" python sdp.py 2 "$2" "$1" .4 10 8 6 2 >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
