for l in .27 .33 .44 .5 .6 .75 .9; do
  SAVE=w$l python normal.py 2 2 "$l" 6 6 0 >"normal$l.log"
  echo "$l $(grep margin normal$l.log|tail -1)"
done
