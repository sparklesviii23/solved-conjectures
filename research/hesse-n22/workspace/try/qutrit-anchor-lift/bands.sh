for h in ".22 2.28" ".12 2.38" ".1 2.4" ".17 2.83" ".17 1.83" ".17 3.2" ".17 1.4" ".17 0"; do
 set -- $h
 name="f$1-$2"
 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" FILL=2 python slack.py "$1" "$2" 10 8 8 6 1 2 2 .75 >"$name.log" 2>&1
 echo "$name $(tail -2 "$name.log" | head -1)"
done
