for h in ".17 2.33 min" ".17 0 weight" ".17 0 min" ".08 2.42 min"; do
 set -- $h
 name="a$1-$2-$3"
 EXACT=1 CYCLE=1 SEED=0 FOCUS=1 SAVE="$name" python affine.py "$1" 84 4 14 2 2 1 "$2" .75 "$3" >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
