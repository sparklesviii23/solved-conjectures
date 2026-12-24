#!/bin/sh
# Replay: sh family.sh > logs/family.log   For block sizes (a1,a2,a3): I = I_{a1,a1-1} I_{a2,a2-1} I_{a3,a3-1}.
# By the Euler lemma (result.md, Theorem 1) sdepth I = n-3 when prod(a_i-1) > n, and sdepth S/I <= n-3 when
# prod(a_i-1) >= sum C(a_i,2).  The only computer step: a partition of the faces of D with tops >= n-3 (sdepth S/I >= n-3),
# found by SAT (encoding B), written to cert/, and re-checked by check_part.py.
cd "$(dirname "$0")"
PY=python3
for t in "3 3 4" "2 4 5" "3 3 5" "2 5 5" "2 4 6" "3 3 6"; do
  set -- $t; n=$(($1+$2+$3)); k=$((n-3)); tag="j$1$2$3"
  $PY -I joindual.py $1 $2 $3 > logs/$tag.in
  $PY -I -c "
import itertools,sys
a=[$1,$2,$3]; bl=[]; s=0
for x in a: bl.append(list(range(s,s+x))); s+=x
g=[sum(1<<v for v in p+q+r) for p in itertools.combinations(bl[0],a[0]-1) for q in itertools.combinations(bl[1],a[1]-1) for r in itertools.combinations(bl[2],a[2]-1)]
print($n,' '.join('%x'%x for x in g))" > cert/${tag}_ideal.txt
  echo "== blocks $t  n=$n  k=$k"
  perl -e 'alarm 1400; exec @ARGV' $PY -I verify.py "$(cat logs/$tag.in)" Q $k cert/${tag}_Q$k.txt && \
  $PY -I check_part.py "$(cat cert/${tag}_ideal.txt)" Q $k cert/${tag}_Q$k.txt
done
