for h in ".74 0 1" ".75 1 1" ".7375 0 2" ".74 0 2" ".75 1 2";do
 set -- $h
 name="k$1-$2-$3"
 IT=100 H="$3" TOP=.4 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" python cov.py 2 "$2" "$1" .4 10 8 6 2 >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
