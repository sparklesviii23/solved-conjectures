for h in ".8" ".85" ".75" ".825" ".775" ".9";do
 name="w$h"
 DYLIB=../qutrit-anchor-weights/scatter.dylib SAVE="$name" python wide.py 2 1 .75 "$h" 10 8 6 2 >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
