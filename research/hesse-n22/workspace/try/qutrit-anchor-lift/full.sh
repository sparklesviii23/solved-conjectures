for h in "0 3" ".05 2.95" ".1 2.9" ".15 2.85" ".2 2.8" ".25 2.75" ".3 2.7" "0 4"; do
 set -- $h
 name="aa$1-$2"
 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" FILL=2 python slack.py "$1" "$2" 10 8 8 6 1 2 2 .75 >"$name.log" 2>&1
 echo "$name $(tail -2 "$name.log" | head -1)"
done
