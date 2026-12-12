for h in "1.1 0" "1.25 0" "1 0" "1.25 1.25" "1.5 0" "1.02 0";do
 set -- $h
 name="v$1-$2"
 SLACK=1 H="$1" T="$2" TOP=.4 IT=100 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" python variance.py 2 1 .75 .4 10 8 6 2 >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
