for n in 2 3 4 6 9; do
 BOX=1 EXACT=1 BERN=$n CYCLE=1 SEED=0 FOCUS=1 SAVE=be$n python affine.py .17 68 3 14 2 2 1 2.33 .75 min >be$n.log 2>&1
 echo "$n $(tail -1 be$n.log)"
done
