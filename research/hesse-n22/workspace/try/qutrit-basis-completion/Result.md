# Completing a subnormalized three-outcome strategy

**Exact observation.** Let $M_i\succeq0$ be three qutrit effects with $\sum_i M_i\preceq tI$ and $\operatorname{tr}M_i\le t$. Define
$$
 N=tI-\sum_i M_i,\qquad e_i=t-\operatorname{tr} M_i,\qquad
 T_i=M_i+\frac{e_i N}{\operatorname{tr}N}.
$$
Set the fraction to zero when $N=0$. Since $\sum_i e_i=\operatorname{tr} N$, the $T_i$ are positive, sum to $tI$, and have trace $t$ each. They form a scaled mixture of labelled orthonormal bases.

For the last assertion take $t=1$ by rescaling, with the zero case immediate. If all three effects have rank at least two then the sum of the dimensions of their supported traceless Hermitian spaces is at least nine. The sum map into traceless qutrit matrices has dimension at most eight in the image. A nonzero kernel element gives a two-sided perturbation, so such a tuple cannot be extreme. If one effect has rank one it is a projection. The other two are complementary on the orthogonal plane, where their shared eigenbasis gives a mixture of the two assignments by the unit trace condition. Compact convexity now proves the claim.

The correction obeys
$$
 0\preceq T_i-M_i\preceq \mu N+(1-\mu)e_i I
 \qquad(0\le \mu\le1)
$$
because it is separately at most $N$ and $e_i I$. Thus one can use the polynomial upper bound
$$
 M_i-\alpha(\operatorname{tr} M_i)I+\mu N+(1-\mu-\alpha)e_i I
$$
on the scaled loss effect. This applies in particular to $M_i=w_iw_i^*$ at the iterative steps of the [polynomial polar approximation](../qutrit-algebraic-bases/Result.md), $t=d^2$. The conclusion here concerns a mixture, whereas the polar approximation also gives a separate bound for the specified true basis.

## Six-contact test

[fill.py](fill.py) adds independent positive matrix and nonnegative scalar slacks to the existing ternary strategy with the linear constraints
$$
 \sum_i M_i-(\operatorname{tr}M_0)I+N-e_0I=0,\quad
 \operatorname{tr}M_i-\operatorname{tr}M_0+e_i-e_0=0 .
$$
These are the two types of balance equation above, with the common $t$ eliminated. Each PSD slack is represented by a Gram ansatz. Four floating-point searches at $0.79313$ found no positive margin. This is a negative search result only. Logs for [zero](x0.log), [one](x1.log), [half](x.5.log), and [half with larger quartets](x4.log) record the solver output.

Use the numerical environment and sibling modules of the [six-contact relaxation](../qutrit-support-descent/Six-seven.md). The compilation command is for macOS.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
for m in 0 1 .5
do
  MU=$m SAVE=x$m IT=43 TOL=2e-8 python fill.py .79313 3 8 6 4
done
MU=.5 SAVE=x4 IT=44 TOL=2e-8 python fill.py .79313 4 8 6 4
~~~
