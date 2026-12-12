for h in ".0001 2.4999" ".1 2.4" ".17 1.33" ".17 .95" ".17 3.83" ".17 0"; do
 set -- $h
 name="ac$1-$2"
 BOX=1 EXACT=1 PP=0,.06,.105,.17,.25,.333333 CYCLE=2 SEED=0 SAVE="$name" python affine.py "$1" 418 5 19 2 2 1 "$2" .75 min >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
