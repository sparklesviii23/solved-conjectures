for h in ".04 2.96" ".23 2.77" ".26 2.74" ".27 2.73" ".28 2.72" ".29 2.71" ".31 2.69" ".32 2.68";do
 set -- $h
 name="b$1-$2"
 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" FILL=2 python ../qutrit-anchor-lift/slack.py "$1" "$2" 10 8 8 6 1 2 2 .75 >"$name.log" 2>&1
 echo "$name $(tail -2 "$name.log" | head -1)"
 if grep -q '^est [0-9]' "$name.log"; then python ../qutrit-anchor-lift/pack2.py "$name.npz" "$name.gz"; fi
done
