# Binary loss matrices as quadratic multipliers on six contacts

**Floating-point negative result.** At $V=0.79313$, the
[small model](p1.log) and [larger model](p2.log) both missed a positive
margin. This gives no upper bound for the physical problem.
The [two](audit.log) [checks](test2.log) evaluate the added channels
numerically on a genuine frame at zero shift. They do not prove the
target inequality.

Use the [two-eigenvalue word algebra](../qutrit-six-split-quadratic/Result.md)
with $\alpha=(1-V)/3$. If every basis has strictly positive loss, then the
matrix for a repeated label $i$ and a single column assigned to $j$ is
$$
 B_{ij}=((1-2\alpha)s_i-\alpha s_j)I+A_j-A_i\succ0 .
$$
[pairs.py](pairs.py) implements the following new positive tests.

1. $B_{ij}B_{ji}\succeq0$ because the two matrices sum to $V(s_i+s_j)I$
   and therefore commute.
2. For positive matrices $P,Q$, the mixed coefficient of
   $\operatorname{adj}(P+tQ)$ is
   $$
   PQ+QP-\operatorname{tr}(P)Q-\operatorname{tr}(Q)P+
   (\operatorname{tr}(P)\operatorname{tr}(Q)-\operatorname{tr}(PQ))I .
   $$
   This is positive semidefinite. Its quadratic form at a unit vector
   is the mixed coefficient of the two-by-two determinant on its
   perpendicular plane. For positive plane matrices $D,E$ this is
   $\operatorname{tr}(D)\operatorname{tr}(E)-\operatorname{tr}(DE)\ge0$.
   Use binary matrices and both positive spectral parts of the costs.
3. Congruences $K B_{ij} K^*$ can themselves multiply the positive
   matrix and binary tests or enter the ternary balance equations.
   The entries of $K$ depend on the ray geometry. The two spectral
   tests here use the smaller eigenvalue on the contact complement.

The two scalar moment conditions are inherited from the earlier model.
The numerical block checks use no moment assumptions. Use Bash in a
disposable copy with NumPy, SciPy and the earlier solver folders on macOS.

~~~bash
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
export PYTHONPATH=../qutrit-six-split-quadratic:$PYTHONPATH
MASK=111 FULL=1 DIRECTION=1 IT=52 TOL=2e-8 SAVE=audit VIS=1 python audit.py 3 8 6 4 4
MASK=111 FULL=1 DIRECTION=1 IT=52 TOL=2e-8 SAVE=p1 HI=.35 MOMENT=1.65 python pairs.py 3 8 6 4 4
MASK=111 FULL=1 DIRECTION=1 IT=52 TOL=2e-8 SAVE=test2 VIS=1 ADJ=4 BP=4 ALL=1 python audit.py 3 8 6 4 4
MASK=111 FULL=1 DIRECTION=1 IT=52 TOL=2e-8 SAVE=p2 HI=.35 MOMENT=1.65 ADJ=4 BP=4 ALL=1 python pairs.py 4 10 8 6 6
~~~
