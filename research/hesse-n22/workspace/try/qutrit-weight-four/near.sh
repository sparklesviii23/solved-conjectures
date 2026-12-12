for h in ".74 10" ".74 12" ".745 12" ".7375 10" ".7425 12" ".75 12";do
 set -- $h
 name="r$1-$2"
 IT=120 TOL=1e-10 Q=2 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" python quartic.py 2 0 "$1" .4 "$2" 8 6 2 >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
