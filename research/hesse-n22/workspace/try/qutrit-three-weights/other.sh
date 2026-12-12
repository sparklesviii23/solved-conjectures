for h in ".4 0" ".4 1" ".65 1"; do
 set -- $h
 name="test$1-$2"
 PP=0,.25,.6,.87,1,1.12,1.33,1.6,2,2.4,3 INITIAL=8 CYCLE=2 SAVE="$name" python probe.py 128 "$1" .75 2 1 "$2" 55 >"$name.log" 2>&1
 echo "$name $(tail -1 "$name.log")"
done
