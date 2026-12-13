# An exact quadratic test for all first columns

**Scope.** This is a local equivalence for any ordered triple of Hermitian qutrit costs, including repeated labels. It does not show that some triple wins for every contact frame.

Let $C_i,C_j,C_k$ be the costs in the three slots. At visibility $v$ take $C_a=A_a-(1-v)\operatorname{tr}(A_a)I/3$. Write $M^\#=(\operatorname{tr}M)I-M$ and set
\[
 A=C_i+C_k^\#,\quad B=C_i+C_j^\#,\quad D=C_j-C_k,
 \quad F(X)=\operatorname{tr}(AX)\operatorname{tr}(BX)
 +\operatorname{tr}(X)\operatorname{tr}(X\operatorname{adj}D).
\]

**Theorem.** Every orthonormal basis assigned in this order has nonnegative total score if and only if $A+B\succeq0$ and there exists $W\succeq0$ such that
\[
 F(X)-\operatorname{tr}(W\operatorname{adj}X)\ge0
\]
on the real nine-dimensional space of Hermitian $X$. Strict positivity of every score is equivalent to the strict version with $A+B,W$ positive definite and the quadratic form positive definite. The form gives one real symmetric nine by nine matrix constraint affine in the quadratic cost monomials and $W$.

## Proof

Fix unit first column $h$, $X=hh^*$ and an isometry $U$ onto its orthogonal complement. The two extreme scores of completions are the eigenvalues of
$\operatorname{tr}(AX)I_2+U^*DU$. Their sum is $\operatorname{tr}((A+B)X)$ and their product is $F(X)$ by the cofactor formula. This proves sufficiency since $\operatorname{adj}X=0$, and proves necessity of the sum condition.

For the other direction minimize the sum of trace pairings with the three costs over positive semidefinite effects of trace one summing to the identity. The extreme points are basis measurements. Indeed if all ranks are at least two, the traceless perturbations on the supports have total real dimension at least nine and summation takes values in dimension eight. A nonzero kernel perturbation works in both signs at small scale. A rank-one effect is a projector. On its orthogonal plane the remaining effects are complementary with trace one, so diagonalizing them gives a mixture of two basis measurements. This argument treats repeated labels as separate slots.

The feasible tuple $I/3,I/3,I/3$ is strictly positive. By semidefinite duality there are a common Hermitian $H$ and scalars $\gamma_a$ with $C_a-H-\gamma_a I\succeq0$ and $\operatorname{tr}H+\sum_a\gamma_a$ equal to the minimum $m\ge0$. Reduce each scalar by $m/3$ so the last expression becomes zero. Call the resulting slacks $L,J,K$ in slot order. All are positive definite if $m>0$.

Passing from slacks back to costs leaves $F$ unchanged on the entire space. In fact $A,B,D$ change by $-\delta I,\delta I,\delta I$ respectively for $\delta=\gamma_j-\gamma_k$. Use $B-A=D^\#$ and $\operatorname{adj}(D+\delta I)=\operatorname{adj}D+\delta D^\#+\delta^2 I$.

Let $\mathcal A(M,N)=\operatorname{adj}(M+N)-\operatorname{adj}M-\operatorname{adj}N$. Then
\[
 \operatorname{tr}(MX)\operatorname{tr}(NX)-\operatorname{tr}(MXNX)
 =\operatorname{tr}(\mathcal A(M,N)\operatorname{adj}X).
\]
Diagonalize $X$. The coefficient of each pair of distinct eigenvalues is the mixed two by two determinant on that coordinate plane on both sides. For positive semidefinite $M,N$ the mixed adjugate is positive semidefinite since its expectation on any unit vector is that mixed determinant on the orthogonal plane, the trace pairing of one compression with the adjugate of the other.

Put $r=\operatorname{tr}X$, $Q=rI-X$, $l=\operatorname{tr}(LX)$, $T=(J+K)^\#$ and $R=\operatorname{adj}J+\operatorname{adj}K$. Expand the product $(l+\operatorname{tr}(KQ))(l+\operatorname{tr}(JQ))$ using the mixed identity. Since $\operatorname{adj}Q=\operatorname{adj}X+rX$ and $\operatorname{adj}(J-K)=R-\mathcal A(J,K)$, this gives
\[
 F=l^2+l\operatorname{tr}(TX)+\operatorname{tr}(JQKQ)
 +r\operatorname{tr}(RX)+\operatorname{tr}(\mathcal A(J,K)\operatorname{adj}X).
\]
Apply the same identity to the second and fourth terms. With
$W=\mathcal A(J,K)+\mathcal A(L,T)+\mathcal A(I,R)$ the residual is
\[
 l^2+\operatorname{tr}(LXTX)+\operatorname{tr}(JQKQ)+\operatorname{tr}(RX^2).
\]
Each term is a squared norm since $T,R\succeq0$. For strict scores $R\succ0$, making the last term definite and $\mathcal A(I,R)=R^\#\succ0$. This proves both versions.

In particular $\sum_t F(X_t)\ge0$ whenever $\sum_t\operatorname{adj}X_t\succeq0$ for any finite Hermitian list and all basis scores are nonnegative. The matrix constraint survives averaging over costs. Exactness for one triple of fixed costs does not show that averaged moments across many triples come from a common frame.

## A finite set of pivots misses a winning basis

Take $v_0=(17,6,6)/19$, $e=(-12,17,17)/19$, $f=(0,1,-1)$ and
\[
 A_0=(12ee^T+8ff^T+7(ef^T+fe^T))/40.
\]
Use simultaneous cyclic shifts for the other two labels. Each cost has trace one, is positive on the complementary plane and annihilates its ray. These three rays alone do not resolve the identity.

The twelve pivots are the coordinate basis and the three cyclic versions of the basis $v_0,(e+f)/2,(e-f)/2$. The coordinate basis is the polar basis since the ray matrix is positive definite. After anchoring the first ray, the sum and difference of the other two projected rays point along $e,f$ respectively. Normalizing these orthogonal directions and undoing the sum and difference gives the anchored polar basis.

At $v=.793$ every pivot with every permutation has strictly positive extreme sum and product. Every two-label assignment is also strictly positive by Sylvester's criterion on $vI+A_i-A_j$ for every ordered pair. Constant scores are $v$. Yet at $v=.79313$ the cyclic rows generated by $(99,22,-18)/103$ form an orthonormal basis with score
$-21052086263/382984900000$. Both conclusions hold at $v_H$ by monotonicity and the cubic $8c^3-6c-1=0$ for $c=\cos(\pi/9)$, increasing on $c>1/2$.

## Replay

Run `python3 -IS verify.py` and compare with [proof.log](proof.log). The rational checks certify the example and spot-check the identities. The general proof is analytic. The optional NumPy search `python3 find.py` produced [find.log](find.log) in floating point.
