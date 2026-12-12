for h in ".17 2.33 0 3 3" ".17 2.33 4 2 2" ".17 1.33 4 2 2" ".12 1.38 4 2 2" ".12 1.08 4 2 2" ".17 1 4 2 2" ".17 1.83 1 2 2"; do
 set -- $h
 name="te$1-$2-$3-$4"
 TILT="$3" DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" FILL=2 python slack.py "$1" "$2" 10 8 8 6 1 "$4" "$5" .75 >"$name.log" 2>&1
 echo "$name $(tail -2 "$name.log" | head -1)"
done
