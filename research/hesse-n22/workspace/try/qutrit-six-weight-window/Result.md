# Unequal six-contact weights at 79313/100000

**Exact restricted theorem.** Suppose six rank-one projectors on $\mathbb C^3$ satisfy $\sum_i a_iP_i=I$ with $2/5\le a_i\le3/5$. For every collection of $A_i\succeq 0$ satisfying $A_iP_i=0$, there are three orthonormal basis projections $R_b$ and a labelling $i(b)$ such that

$$
 \sum_b\operatorname{tr} (A_{i(b)}R_b)
 \le \frac{20687}{300000}\sum_b\operatorname{tr} A_{i(b)} .
$$

Repetitions are allowed. The certified visibility $V=79313/100000$ strictly exceeds $v_H=(1+4\cos(\pi/9))/6$. Indeed $t=3+6V>6$ obeys $t(t-6)^2>24$, while equality holds at $3+6v_H$. The polynomial is increasing there. Thus any six-contact obstruction at $v_H$ requires a resolving coefficient outside this closed interval in every six-contact resolution. The result concerns the separating costs and their contacts. The general six-contact and unrestricted qutrit theorems remain open.

## Exact replay

Use standard Python 3.10+ without optimization. Only [the checker](replay.py) and [the data](mid.gz) are required for the theorem. The first command proves the bound. The other three are diagnostics.

~~~sh
python3 -IS replay.py mid.gz 79313/100000 6 1.2 1.8
python3 -IS audit.py mid.gz 79313/100000 6
python3 -IS contraction.py mid.gz
python3 -IS masses.py mid.gz
~~~

See [replay](mid-exact.log), [negative controls](audit.log), [contractions](contraction.log) and [mass checks](masses.log). The replay uses integer and rational operations only.

## Proof

Set $u_i=3a_i$ so that $\sum_i u_i=9$, $\sum_i u_iP_i=3I$ and $L=6/5\le u_i\le H=9/5$. Suppose every labelled basis has strictly positive loss with $\alpha=(1-V)/3$. Write $s_i=\operatorname{tr}A_i$, $M=\sum_i u_i s_i/9$, $R=1/\alpha-2$. Then $s_i>0$ and $s_i\le R s_j$ by considering constant and binary assignments.

Use the [basic signed identities, tests and error bound](../qutrit-three-quarters/Result.md), [pooled T corrections](../qutrit-aggregate-bases/Result.md) and [contact counting argument](../qutrit-support-descent/Result.md#counting-proof) with $n=6$. The following describes the specialization.

For distinct $i,j,k$ write $X,Y,Z$ for the projectors, $u,v,w$ for their weights, $x=\operatorname{tr}XY$, $r=2x-1$ and

$$
 D=w(Z-I/3)+[u(X-I/3)+v(Y-I/3)]/4,\qquad
 d=w-(9-u-v)/4 .
$$

The first 140 signed coefficients consist of four groups with multipliers $1,u,v,uv$. Within each group, take $r^h$ for $h=0,1,2$ times the nine conditional matrices $I\ell,Y\ell,D,\operatorname{Herm} YD,\operatorname{Herm}YXD$ where $\ell=(\operatorname{tr} XD,\operatorname{tr}YD,\operatorname{Re}\operatorname{tr}XYD)$. Next take $r^h d(I,Y)$ for $0\le h\le3$. All matrices are tested against $A_i$. These terms vanish after summing over the four completions $k$. The next six use the row identities

$$
 v-(9-u)/5,\qquad vx-(3-u)/5,\qquad
 vY-3I/5
$$

with multipliers $u,1$, in that order. Scalars multiply $I$. They vanish after tracing against $A_i$ and summing over the five available $j$, using $A_iX=0$. The final signed term is $\delta u s_i/6$, giving $30\delta M$ in the ordered sum.

For each ordinary T, B, S or R triple Gram matrix use the indicated nonnegative factor. A positive tag $j$ denotes $u_j-L$ for a local slot numbered from one, a negative tag $-j$ denotes $H-u_j$. The products have degree pattern $(2,1,1)$ up to permutation. For a P block the corresponding endpoints remain 0 and 3. It tests the residual positive matrix $3I-uX-vY-wZ$. Row factors inside a square use unshifted powers. The checker expands every product exactly and clears all denominators before collecting like terms. Nonnegativity is required for the **whole** multiplier on the box. Individual monomial coefficients can have either sign.

The remaining arrays have the same meaning as in the cited proofs. There are 1,848 triple, 292 quartet and 51 conditional pair matrices, all strictly positive definite by exact elimination. No harmonic squares are used. The rank identities and signed transfers keep the quartet weight $u_i u_j u_k u_l$. The three transfer channels exchange costs and the two linear balance defects using $9-u-v-w$ and $3I-uX-vY-wZ$. As in the pooled correction, positivity of the original T effects holds after evaluation. The corrective increments are positive at each ordinary weight monomial after the common scalar shift. Thus the possibly negative coefficients of a shifted multiplier cause no positivity assumption on individual raw T coefficients.

The [distinct-label bounds](../qutrit-support-descent/Result.md#counting-proof) over the larger weight range $[0,3]$ still apply. The corrected and symmetrized triple residual gives charge $D_3M$. The quartet charge $D_4M$ uses $D_4=9\cdot5\cdot4\cdot3(9/5)^3(e_0+4e_1+4e_2/9)$ for the three absolute residual sums. Consequently strict loss implies $30\delta\le D_3+D_4$. The exact result is

$$
 30\delta-D_3-D_4
 =\frac{5823269510629451215042126053}{294130139052518250905600000000}>0.
$$

This proves the claim. The audit also reproduces failure of this particular data file after omitting the conditional pair kernels. The result gives no impossibility assertion for other certificates.

## Floating-point discovery

The optional search used NumPy and SciPy on macOS, with modules in the earlier experiments. From this directory use

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
LO=1.2 HI=1.8 SAVE=qwide IT=56 TOL=2e-8 python window.py .79313 4 6 6
LO=1.2 HI=1.8 python pack.py qwide.npz mid.gz 79313/100000 4 6 6 0
~~~

The [search](qwide.log) and [export](mid-pack.log) led to the checked data. The following searches did not produce a positive margin. They give no upper bounds on visibility.

~~~sh
LO=.75 HI=2.25 SAVE=mid IT=56 TOL=2e-8 python window.py .794 3 6 6
LO=1.3 HI=1.7 SAVE=balanced IT=56 TOL=2e-8 python window.py .794 3 6 6
LO=1.1 HI=1.9 SAVE=wide IT=56 TOL=2e-8 python window.py .794 3 8 6
LO=.8 HI=2.2 SAVE=q22 IT=48 TOL=2e-8 python window.py .79313 4 6 6
LO=1 HI=2 SAVE=q2 IT=47 TOL=2e-8 python window.py .79313 4 6 6
~~~

Logs for [mid](mid.log), [balanced](balanced.log), [wide](wide.log), [q22](q22.log) and [q2](q2.log) include the solver residuals. The same geometry degree alone does not guarantee success when weights vary.

Adding 48 harmonic blocks also [failed to clear the target](a2.log) at the larger window.

~~~sh
LO=1 HI=2 SAVE=a2 ANG=1 IT=47 TOL=2e-8 python window.py .79313 4 6 6
~~~
