#!/bin/sh
# corner_batch.sh: annealing around the balanced corner of Proposition 4, I = 2.
# X=1 is a control (target E >= I+1, which is attainable; success is printed as TIGHT),
# X=2 is the real target (E >= I+2, a counterexample; success would be printed as CE).
for cfg in "18 2 3 3 1" "22 2 3 3 1" "22 2 4 4 2" "26 2 4 4 2"; do
  ./corner 1 $cfg 3000000 1 1000 | cut -c1-400
  for s in 1 2; do ./corner $s $cfg 3000000 2 1000 | cut -c1-400; done
done
