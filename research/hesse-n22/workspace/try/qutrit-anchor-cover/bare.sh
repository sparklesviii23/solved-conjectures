for h in ".25 3" ".25 2.95" ".28 2.92" ".3 2.9";do
 set -- $h
 name="c$1-$2"
 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" FILL=2 python nocost.py "$1" "$2" 10 8 8 6 1 2 2 .75 >"$name.log" 2>&1
 echo "$name $(tail -2 "$name.log" | head -1)"
 if grep -q '^est [0-9]' "$name.log"; then python ../qutrit-anchor-lift/pack2.py "$name.npz" "$name.gz"; fi
done
