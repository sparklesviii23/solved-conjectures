# Quadratic tests with both plane eigenvalues on six contacts

**Floating negative result.** At $V=0.79313$, the tests below did not produce a positive certificate. Even the control with zero smaller eigenvalues missed, although an [analytic argument](../qutrit-pure-cost-jung/Result.md) settles the pure-cost case at $5/6$. This gives no upper bound for any physical system.

Use the [six-slot quadratic model](../qutrit-six-quadratic-orbits/Result.md) with $u_i=3a_i,\ \sum u_i=9,\ s_i=\operatorname{tr}A_i,\ \sum u_i s_i=9$, $Q_i=I-P_i$. Introduce $h_i$ for the smaller eigenvalue of $A_i$ on the plane $Q_i$. The two positive matrices
\[
         A_i-h_i Q_i,\quad (s_i-h_i)Q_i-A_i
\]
have rank at most one. They may enter both the ordinary positive matrix tests and the cost-dependent Gram multipliers $K(\cdot)K^*$. Other factors use $h_i,s_i-2h_i$ and their products with binary scores and plane evaluations.

[words2.py](words2.py) incorporates the plane characteristic polynomial
\[
            A_i^2=s_iA_i-h_i(s_i-h_i)Q_i
\]
inside products of traces. An optional parameter ETA fixes $\sum u_i h_i/9$, making it possible to sum out an unmarked vertex carrying only $u_i h_i$. The weighted mean theorem implies [$\sum u_i h_i/9<0.35$](../qutrit-six-average-spectrum/Result.md) under strict loss. The [cost moment bound](../qutrit-six-cost-moment/Result.md) gives $\sum u_i^2s_i/9<1.65$. These supply the two cuts HI and MOMENT. Neither cut requires an independence assumption.

[Small](small.log) and [large](large.log) used both cuts. [Pure](pure.log) used the second and HI set to zero. [Fixed average](eta.log) used the second and ETA equal to $1/4$. The numerical estimates were all within $10^{-7}$ of zero. Solver residuals are in the logs.

[Direct checks](check.log) and [fixed-average checks](eta-check.log) compared 1,500 contractions per run against numerical evaluation and tested the two-dimensional determinants. [Zero-shift](audit.log) and [fixed-average zero-shift](eta-audit.log) checks tested all 2,100 positive blocks in the small model without the cuts. These are sample checks.

Run from this directory using NumPy and SciPy and the earlier solver folders. The compilation command is for macOS.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
python check2.py
ETA=.25 python check2.py
MASK=111 FULL=1 DIRECTION=1 VIS=1 python audit.py 3 8 6 4 4
MASK=111 FULL=1 DIRECTION=1 VIS=1 ETA=.25 python audit.py 3 8 6 4 4
export MASK=111 FULL=1 DIRECTION=1 IT=52 MOMENT=1.65
HI=.35 SAVE=small python program.py 3 8 6 4 4
HI=0 SAVE=pure python program.py 3 8 6 4 4
ETA=.25 SAVE=eta python program.py 3 8 6 4 4
HI=.35 SAVE=large python program.py 4 10 8 6 6
~~~
