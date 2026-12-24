#!/bin/zsh
# Exhaustive search for counterexamples to Question 1 (target depth >= d+i+1), all generator
# sets up to isomorphism, all admissible J (after the reductions in result.md).
cd "${0:A:h}"
out=exhaustive_summary.txt; : > $out
for n in 3 4 5 6 7; do for d in 1 2 3; do for i in 1 2 3 4 5; do
  [ $((d+i+1)) -le $n ] || continue
  [ $n = 7 ] && [ $d = 3 ] && continue
  ./hdepth search $n $d $i 0 0 | grep -E "SUMMARY|CEX0|UNFINISHED|SKIP" >> $out
done; done; done
grep -c CEX0 $out | sed 's/^/counterexample lines: /' >> $out
