# Four outcomes, test just above five sixths

Floating search only. In the rank pattern $(2,1,1,1)$, let $s$ be the sum of
the three ordinary weights. The two-ray conditional search from
[the 0.815 result](../qutrit-four-filter-primal/Result.md) at $V=0.833334$
gave a positive estimate on the upper intervals with $s\ge 1.65$.
The [wide low interval](lo.log) and [three](b155.log) [smaller](b160.log)
[intervals](b165.log) below 1.65 returned no positive margin.
None of the estimates here is an exact certificate.
The [merged flag proof](../qutrit-merged-flag-witness/Result.md) supplies a
genuine obstruction even at $5/6$ in the first of those small intervals.

## Discovery replay

Run in Bash on macOS from this folder with the same dependencies as the
0.815 search. The compiled scatter helper and the logs are for discovery.

~~~bash
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
export VIS=.833334 XI=.701706 IT=65 MD=min2
for args in '1.425 1.9 lo' '1.9 2.2 mid' '2.2 2.4 hi'
do
  set -- $args
  LO=$1 S=$2 SAVE=$3 python capac.py 8 >$3.log 2>&1
  tail -1 $3.log
done
export VIS=.833334 XI=.701706 IT=65 MD=min2
for args in '1.425 1.7 lo1' '1.7 1.8 lo2' '1.8 1.9 lo3'
do
  set -- $args
  LO=$1 S=$2 SAVE=$3 python capac.py 8 >$3.log 2>&1
  tail -1 $3.log
done
export VIS=.833334 XI=.701706 IT=65 MD=min2
for args in '1.425 1.55 b155' '1.55 1.6 b160' '1.6 1.65 b165' '1.65 1.7 b170'
do
  set -- $args
  LO=$1 S=$2 SAVE=$3 python capac.py 8 >$3.log 2>&1
  tail -1 $3.log
done
~~~
