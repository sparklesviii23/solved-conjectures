# Raised weights on four slots

**Numerical negative result.** At $V=0.79313$ with six contacts, neither
the [degree-two](wt2.log) nor [degree-three](wt3.log) extra quartet
multipliers gave a positive margin. They give no upper bound.

Use the [six-slot contractions](../qutrit-six-orbit/Result.md) with
$u_i=3a_i$. For distinct quartet indices multiply the product of their
four weights by either $u_i-0.3885$ or $3-u_i$ for a selected index.
The first multiplier follows from the
[five-outcome theorem](../qutrit-five-outcome-796/Result.md) under strict loss.
Include separate placements relative to the labelled slots. The integer
exponents also occur in the determinant and adjugate zero identities.
The raised slot cannot be removed by the first moment rule. Other
eligible slots can be contracted after fixing the raised slot.
The numerical [check](physical.log) uses a physical frame in this weight
window, evaluates the contractions and tests the positive blocks at zero
shift using all 720 permutations. This is a sample check.
[Model size](dim3.log).

From a disposable copy with the preceding numerical setup on macOS, use Bash.

~~~bash
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
IT=49 TOL=2e-8 SAVE=wt2 RAISE=2 python raised.py 3 8 6 4
IT=49 TOL=2e-8 SAVE=dim3 COUNT=1 RAISE=3 python raised.py 3 8 6 4
IT=49 TOL=2e-8 SAVE=wt3 RAISE=3 python raised.py 3 8 6 4
IT=49 TOL=2e-8 SAVE=physical RAISE=3 python physical.py 3 8 6 4
~~~
