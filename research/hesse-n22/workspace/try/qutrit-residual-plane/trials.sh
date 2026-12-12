for h in ".4 .4 .75" ".65 .65 .75" ".4 .4 .74" ".4 .4 .735" ".75 1 .75" ".85 1 .75" ".55 .55 .75";do
 set -- $h
 name="p$1-$2-$3"
 TOP="$2" DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" python plane.py 2 1 "$3" "$1" 10 8 6 2 >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
