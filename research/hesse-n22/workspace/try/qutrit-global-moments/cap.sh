for h in "1.5 0" "1.25 0" "1.1 0" "1.25 1" "1.5 1" "2 1" "1.1 1";do
 set -- $h
 name="cap$1-$2"
 CAP="$1" TOP=.4 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" IT=100 python cap.py 2 "$2" .75 .4 10 8 6 2 >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
