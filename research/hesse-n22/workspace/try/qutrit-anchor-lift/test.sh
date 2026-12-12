for h in ".0001 2.4999" ".1 2.4" ".15 1.65" ".17 2.33"; do
 set -- $h
 name="ex$1-$2"
 PP=0,.06,.105,.17,.25,.333333 CYCLE=1 SEED=0 SAVE="$name" python sample.py "$1" 418 5 15 2 2 1 "$2" .75 min >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
