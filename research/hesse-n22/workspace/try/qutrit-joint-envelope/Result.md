# Unrestricted projective simulation of qutrit POVMs at 29/40

**Theorem (computer-assisted).** Every finite measurement on complex three-space with effects \(E_i\) admits a simulation of
\[
 vE_i+\frac{1-v}{3}\operatorname{tr}(E_i)I,\qquad v=29/40=0.725,
\]
by randomly choosing orthonormal bases and assigning their columns to outcomes. There are no restrictions on weights, ranks, phases or number of outcomes. This improves the unrestricted 18/25 result. It leaves 3/4 open.

## Exact check

Keep the sibling experiments qutrit-projected-sos and qutrit-tilted-bands in place. From this directory use Python 3.13 or a compatible interpreter with only the standard library.

```sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/replay.py" 5
python3 -IS "$D/audit.py"
```

[Replay](replay.log) · [independent algebra and mutation tests](audit.log) · [Gram integers](p725.gz) · [rational tables](bands). The worker count is optional. The mathematical reduction is given here, with earlier arguments linked below. The checker verifies the finite inequalities used by the reduction. This is not a proof-assistant formalization.

## 1. Reduction

Use the [separation and binary-test arguments, Sections 1–2](../qutrit-tilted-bands/Result.md). Briefly, if the theorem fails, separate the desired effects strictly from the compact convex hull of labelled bases by Hermitian scores \(H_i\). Maximize the separator over all input POVMs. The dual minimizes \(\operatorname{tr}T\) under \(A_i=T-D_v(H_i)\succeq0\), where \(D_v\) denotes depolarization. Strict feasibility and complementary slackness give an optimal measurement supported on the cost kernels. Spectrally split the effects and choose a vertex of the coefficients resolving the identity. Linear dependence bounds the support by nine. Thus
\[
 \sum_i p_i P_i=I/3,\quad 0<p_i\le1/3,\quad n\le9,\quad A_iP_i=0,
 \quad P_i\text{ rank-one projectors}.
\]
The weights sum to one. Repeated parent labels can be merged. Set \(\alpha=(1-v)/3=11/120\), \(s_i=\operatorname{tr}A_i\). Inverting depolarization shows that **every** labelled basis has strictly negative score
\[
 \sum_a (\alpha s_{i_a}-\operatorname{tr}(A_{i_a}R_a)).
\]
A constant assignment excludes a zero trace. Let \(M=\sum p_i s_i\) and \(m=\min_i s_i\). Binary assignments imply \(s_i<(1/\alpha-2)m\). Hence \(11/100 < m/M\le1\). We will contradict strict separation throughout this interval.

For labels i,j denote their weights by p,q and their traces by s,t. Put \(X=P_i,Y=P_j, x=\operatorname{tr}XY\), \(y=\operatorname{tr}(A_iY)/s\), \(z=\operatorname{tr}(A_jX)/t\). Thus \(0\le y,z\le1-x\).

## 2. A local triple inequality

[cert.py](cert.py) verifies the new integer arrays using the operator representation in [the projected Gram argument, Section 1](../qutrit-projected-sos/Result.md). We spell out the changes and signs. In an ordered triple of distinct indices write Z for the third projector, \(L=7Z-3I+X+Y\), \(r=2x-1\), and \(H(B)=B+B^*\). Form the nine operators
\[
 (I l,Y l,L,H(YL),H(YXL)),\qquad
 l=(\operatorname{tr}XL,\operatorname{tr}YL,\operatorname{Re}\operatorname{tr}XYL).
\]
Concatenate them multiplied by \(r^j\) for j=0,1,2. Then append \(r^j(I,Y)\) for j=0,1,2,3. Write f for the linear combination with the first 35 integers of p725.gz. Put \(F_X=f(X,Y,Z)+f(X,Z,Y)\). Here 7 and 3 are just coefficients of the polynomial. We never assume uniform weights or nine active contacts.

The next integer is a proposed margin b. The remaining entries are lower triangles of positive Gram matrices, with degree parameter ten. They generate a ternary effect \(T_X\), an ordered binary singleton matrix B (repeat X, singleton Y) and positive slack \(S_X\). T and S include the Y,Z swap. Each term is a positive matrix Gram sum on monomials times columns, scalar monomials times I, or monomials times conjugate cross products. The scalar multipliers are nonnegative by Cauchy–Schwarz and Gram positivity. The checker verifies positive pivots and exact divisions. It represents operators as \(cI+VDV^*\) with V the three columns, uses the adjugate identity and bounds norms by coefficient sums, also for singular triples. The packed powers use base 16. The sum of monomial degrees is at most 12 in these computations.

Put \(U=\sum_{\rm cyc}T_X\), \(\tau=\operatorname{tr}U/3\). The checker bounds
\[
 |3\operatorname{tr}T_X-\operatorname{tr}U|+\|3U-I\operatorname{tr}U\|\le9h.
\]
Adding \((\tau-\operatorname{tr}T_X)I/3-(U-\tau I)/3+hI\) to each T changes it by an operator between 0 and 2hI, makes every trace \(\tau+3h\), and makes the sum that multiple of I. This is a nonnegative mixture of labelled bases. Indeed, after normalization an extreme trace-one triple must have a rank-one effect since otherwise traceless support perturbations have at least nine real dimensions against eight sum constraints. A rank-one effect is a projector, leaving complementary diagonalizable effects on its plane. Zero mass contributes zero.

Write W for B with X,Y interchanged, and Sym for addition of the Y,Z swap. Before correcting T, the combined **loss** operator at X is
\[
 C_X=T_X-\alpha\operatorname{tr}(T_X)I+
 \operatorname{Sym}\big(W-B+[(1-2\alpha)\operatorname{tr}B-\alpha\operatorname{tr}W]I\big).
\]
Indeed each eigenvector of B can be the singleton, with its orthogonal plane assigned to X. Correcting T increases loss by at most 2hI. With \(Q=I-X\), the checker bounds
\[
 \|Q(C_X+S_X+F_X+bI)Q\|\le\eta.
\]
For the positive common integer scale d in the file, let \(t_0,\ldots,t_{34}\) be the coefficients of f divided by d, and \(t_{35}=(b-2h-\eta)/d\). Thus the score of the corrected tests divided by d is at least
\[
 \sum_{i\text{ in triple}}\operatorname{tr}\big(A_i(F_{P_i}/d+t_{35}I)\big).
\]
This argument needs no sign assumption on the corrected constant.

## 3. Weighted pair reduction

Multiply each unordered triple by \(3p_i p_j p_k\) and sum. In each ordered term sum out k. Then L becomes
\[
 7(I/3-pX-qY)-(1-p-q)(3I-X-Y)
 =(1/9-p)(8X+Y-3I)+(1/9-q)(X+8Y-3I).
\]
The other eight terms acquire the factor \(1-p-q\), as does half the constant per order. For \(a+b=9\) define
\[
 l'=(a+bx-3,ax+b-3,6x),\quad
 W(a,b)=(l',y l',by-3,2(b-3)y,2bxy).
\]
These are the contractions of the nine operators with \(A_i/s\) after substituting \(aX+bY-3I\). Define
\[
 V(a,b)=\sum_{k=0}^8(t_k+r t_{9+k}+r^2t_{18+k})W_k(a,b),
 \quad R=t_{35}/2+\sum_{j=0}^3 r^j(t_{27+2j}+y t_{28+2j}),
\]
\[
 G(p,q,x,y)=(1/9-p)V(8,1)+(1/9-q)V(1,8)+(1-p-q)R.
\]
The total triple score is bounded below by
\[
 3\sum_{i<j}pq B_{ij},\qquad B_{ij}=sG(p,q,x,y)+tG(q,p,x,z).
\]
The table verifier obtains the six cubics by exact interpolation at 0,1,2,3 for the constant and linear parts in y. The degree bound follows directly from W. [audit.py](audit.py) additionally compares with the direct ordered sum on an unequal-weight rational frame.

## 4. Conditional pair scores and table verification

Take the [pair measurements and rotation bound of Sections 4–5](../qutrit-tilted-bands/Result.md). The following describes the precise substitution for this proof. In a band \([l,h]\) for \(m/M\) use one of two rescalings, according to the normalized flag in each table.

* Ordinary tables use \(M=1\) and an upper bound \(m_* = h\) on m.
* Normalized tables scale all costs so \(m=l\). Then \(m_*=l\) and \(M\in[l/h,1]\). Both endpoint inequalities are checked with the same coefficients, sufficing by affinity in M.

In both cases \(m\ge l\), \(M\le1\). The binary tests and the mean give the cell bounds
\[
 \frac{(1-v) M_{\min}}{v(2-3p)}\le s\le
 \min\left(\frac{1+2v}{1-v+3vp},\ l+(1-l)/p,\ (1/\alpha-2)m_*\right).
\]
The polygon routine uses the same binary bounds as the earlier proof, on the full incident rectangles. It suppresses pairs only when ruled out by the binary inequalities or by \(p(s-l)+q(t-l)>1-l\). The remaining overlap range also respects \(9pqx\le(1-3p)(1-3q)\).

Draw ordered pairs with probabilities \(3pq(1-x)/2\). The first marginal is p and the normal projector has conditional mean \((I-X)/2\), hence unconditional mean \(I/3\), by completeness. Give the normal to a minimum-trace label. Optimize the two remaining columns in their plane. The minimum pair cost times \(1-x\) is
\[
 Q=\tfrac12\left(sy+tz-\sqrt{(1-x)(sy+tz)^2+x(sy-tz)^2}\right).
\]
Coincident rays have zero pair probability. Give these tests nonnegative unconditional and first-label multipliers H and \(\lambda_i\). The combined score including triples is at least
\[
 \sum_i p_i[\lambda_i(\alpha s_i-(1/2-\alpha)m_*)+H(2\alpha M-vm_*/3)]
 +3\sum_{i<j}pq E_{ij},
\]
\[
 E_{ij}=B_{ij}+\frac{\alpha}2(1-x)(\lambda_i t+\lambda_j s)
 -(H+(\lambda_i+\lambda_j)/2)Q.
\]
The table checks
\[
 E_{ij}\ge A_i'+B_i'x+C_i'y+D_i't+A_j'+B_j'x+C_j'z+D_j's.
\]
For this step it uses the earlier affine lower bound on the rotation gain over the symmetric polar cost. At a node pair the bound holds on the incident rectangles. The polygon vertices are affine in x on their validity intervals. Substitution \(x=1-u^2\) gives degree at most eight in u since the new cubics may multiply y or z. The verifier rounds the square-root endpoints outward on a grid of spacing \(10^{-9}\), clears denominators and verifies nonnegative Bernstein coefficients, subdividing as needed. Its transform has positive common factor \(280\cdot10^{72}\). Bilinear interpolation recovers B exactly at fixed x,y,z. The only same-label products in the pair cost that need an inequality are \(\lambda_i s_i\) and \(\lambda_j s_j\). Monotonicity of each multiplier in its own trace makes the average product at least the product of averages, which suffices since the polar cost is subtracted. The rotation gain is bounded on the entire incident rectangle before averaging.

For fixed i, summing \(q(1,x,y,t)\) over the other labels gives \((1-p,1/3-p,1/3,M-ps)\). Hence the lower bound is at least \(\sum_i p_i R_i\), where
\[
 R_i=\lambda_i(\alpha s_i-(1/2-\alpha)m_*)+H(2\alpha M-vm_*/3)
 +3[A_i'(1-p)+B_i'(1/3-p)+C_i'/3+D_i'(M-ps)].
\]
For every active cell the checker verifies
\[
 p[R_i-\nu(s-M)-10^{-12}]-\mu(1-9p)\ge0,\qquad \mu\le0
\]
by tensor Bernstein coefficients of bidegree (3,2). Summing gives \(\sum_i p_i R_i\ge10^{-12}+\mu(n-9)\ge10^{-12}\). All tests were nonnegative combinations of labelled bases, contradicting strict separation. The replay checks complete coverage, including the two different normalizations. This proves the theorem.

## What happens at 3/4

**Exact negative result for this fixed average.** On the Hesse SIC take nine equal probabilities and costs \(A_i=(I-P_i)/2\). Keep the verified T correction and B matrices fixed and vary the visibility in the score. [ceiling.py](ceiling.py) evaluates the resulting effects on all ordered distinct Hesse triples. The rays are cyclic shifts of \((0,1,-\omega^j)/\sqrt2\), with \(\omega\) a primitive cube root of unity. Every off-diagonal inner product is minus a power of \(\omega\) divided by two. Taking real parts uses just the two values 1 and −1/2. For the aggregate effect E of one label, its cost is \((\operatorname{tr}E-\operatorname{tr}P_iE)/2\) and its offset is \((1-v)\operatorname{tr}E/3\). Counting the two orders of the other labels doubles both sums. The exact zero of the score is
\[
 \frac{775317439533908907}{1039841411283837664}\approx 0.7456112356.
\]
Run `python3 -IS ceiling.py` for the [log](ceiling.log). The extra unconditional and conditional pair averages with fixed normal report also have negative score at 3/4, since the total offset is 1/4, the normal alone costs at least 5/16 on average, and the plane cost is nonnegative. This obstructs raising the visibility of the **fixed average**. It does not exclude other triple coefficients, adaptive reweighting, or individual labelled bases and gives no counterexample to N22.

## Floating proposal generation

The exact proof uses the stored integers and tables. Numerics were used to find them. A Clarabel program searches positive Gram blocks and polynomial coefficients. For each proposal a HiGHS linear program estimates the achievable margin in a trace band. Its dual multipliers provide another linear constraint for the next Gram search. On a working copy with NumPy, SciPy, Clarabel and highspy installed, run

```sh
export PYTHONPATH=../qutrit-projected-sos:../qutrit-tilted-bands
python program.py 8 .75 .4 .405 6 18
python program.py 10 .73 .4 .405 8 14
python program.py 10 .725 .4 .405 10 16
python make.py opt10_0.725_0.4.npz 10 .725 trial.gz
```

[3/4 diagnostic](probe75.log) · [0.73 diagnostic](larger.log) · [0.725 search](large725.log). The first two searches failed to obtain a positive fitted margin. Some steps had poor numerical accuracy. These are exploratory failures, with no rigorous ceiling for the entire class. The successful run used the final candidate after ten updates. As a separate diagnostic, adding a projected qubit test to the degree-eight search also failed on the tested band, see [log](plane725.log) and replay via `python plane.py 8 .725 .4 .405 8 15`.

The integer rounding clips negative eigenvalues and adds a diagonal allowance. The exact residual calculation charges for the change. To propose the table for an ordinary band run `python certify_band.py p725.gz .4 .405 10 1`. For a normalized band run `python nfit.py p725.gz .46 .47 12 1`. The table files record the endpoints, grid sizes, normalization flag and tilt. Search grids and trajectories varied during exploration, so regenerated proposals may differ. The exact replay requires no solver and checks the full intervals independently.

A [degree-ten rerun at 3/4](large75.log) using `python program.py 10 .75 .4 .405 10 16` did not find a positive margin either. Its first conic step returned NumericalError. This is floating evidence only. A separate [substitution test](stress.log) via `python3 -IS stress.py` recomputes the projected bound at 3/4 using the stored Gram integers. The Hesse pair expression is negative. Its magnitude includes a polynomial residual bound and should not be interpreted as the physical score. The fixed-average calculation above tests the physical score directly.
