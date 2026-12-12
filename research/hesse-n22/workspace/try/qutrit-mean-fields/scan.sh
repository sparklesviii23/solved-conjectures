for h in ".74 .30769 .8 10" ".75 .70 1 10" ".7375 .30769 .8 10" ".75 .60 .8 10" ".74 .30769 .8 12" ".75 .50 .65 12" ".7375 .30769 .8 12" ;do
 set -- $h
 name="e$1-$2-$4"
 IT=85 TOP="$3" DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" python extra.py "$1" "$2" "$4" 8 6 >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
