for h in ".735 0 1 6" ".735 0 2 6" ".75 1 2 6" ".735 0 1 8" ".74 0 2 8";do
 set -- $h
 name="q$1-$2-$3-$4"
 IT=100 TOP=.4 Q="$3" SIDE="$4" DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" python quartic.py 2 "$2" "$1" .4 10 8 6 2 >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
