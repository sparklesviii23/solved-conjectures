for h in "1.25 1" "1.25 1.5" "1.1 1" "1.1 1.1" "1.25 .75" "1.1 .8" "1.1 1.3" "1.5 1" "1.5 1.5" "2 2";do
 set -- $h
 name="j$1-$2"
 SLACK=1 H="$1" T="$2" TOP=.4 IT=100 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" python variance.py 2 1 .75 .4 10 8 6 2 >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
