for h in "1 .74" "4 .74" "0.3 .74" "-0.2 .74" "1 .735" "4 .735";do
 set -- $h
 name="r$1-$2"
 RHO="$1" IT=100 TOL=1e-10 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" python rational.py 2 0 "$2" .4 10 8 6 2 >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
