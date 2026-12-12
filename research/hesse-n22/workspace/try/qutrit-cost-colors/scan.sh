for l in .27 .33 .44 .5 .6 .75 .9; do
  SAVE=u$l python master.py 2 2 "$l" 6 6 0 >"s$l.log"
  echo "$l $(grep margin s$l.log|tail -1)"
done
