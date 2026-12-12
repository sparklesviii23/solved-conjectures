for h in "0 3.1" "0 3.25" ".05 3.2" ".1 3.15" ".15 3.1" ".2 3.05" ".25 3" ".3 2.95";do
 set -- $h
 name="b$1-$2"
 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" FILL=2 python ../qutrit-anchor-lift/slack.py "$1" "$2" 10 8 8 6 1 2 2 .75 >"$name.log" 2>&1
 echo "$name $(tail -2 "$name.log" | head -1)"
 if grep -q '^est [0-9]' "$name.log"; then python ../qutrit-anchor-lift/pack2.py "$name.npz" "$name.gz"; fi
done
