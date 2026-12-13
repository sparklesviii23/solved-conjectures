# Six labels are necessary and sufficient on Hesse

**Exact theorem.** Put \(\omega=e^{2\pi i/3}\). Number the nine Hesse rays by \(3a+b\) for \(a,b\in\{0,1,2\}\). A representative is the left cyclic shift by \(a\) of \((1,-\omega^b,0)/\sqrt2\). Denote its projector by \(P_i\). Put
\[
 v_H=\frac{1+4\cos(\pi/9)}6,\quad T=3+6v_H,\quad \alpha=(1-v_H)/3=(9-T)/18.
\]

Call a nonempty subset \(S\) sufficient if, for every choice \(A_i\succeq0,\ A_iP_i=0\) on \(S\), some orthonormal basis \(u_1,u_2,u_3\) and labels \(\ell(1),\ell(2),\ell(3)\in S\) satisfy
\[
 \sum_{j=1}^3 \bigl(\langle u_j,A_{\ell(j)}u_j\rangle-\alpha\operatorname{tr}A_{\ell(j)}\bigr)\le0.
\]
Repeated labels are allowed. The subset is fixed before the costs are chosen. The basis and assignment may depend on the costs.

* Every subset of at most five labels fails.
* Exactly 72 of the 84 six-label subsets are sufficient. They are the complements of **linearly independent triples**. The other twelve omit a line in the affine plane over \(\mathbb F_3\).
* Every subset of seven or more labels is sufficient.
* For every sufficient subset the threshold is sharp. The only costs with minimum shifted loss zero are \(A_i=c(I-P_i)\) for one common \(c\ge0\).
* On each sufficient six-label subset there is a unique probability distribution on labeled basis projectors whose **mean** shifted loss is nonpositive for all complementary costs, up to phase and outcome ordering. It assigns positive mass to all 17 independent triples in that subset, with their polar bases.

These are contact inequalities on prescribed directions. No resolution of the identity on the selected subset is assumed. The result does not imply the same statement for six arbitrary rays or a projective simulation of an arbitrary measurement with six outcomes. The full unrestricted qutrit threshold is open.

## 1. Optimal bases at the isotropic costs

Set \(Q_i=I-P_i\). The isotropic choice \(A_i=Q_i\) gives shifted loss
\[
 3-6\alpha-\sum_j\langle u_j,P_{\ell(j)}u_j\rangle
 =T/3-\sum_j\langle u_j,P_{\ell(j)}u_j\rangle.
\]
When the assigned rays span at most two dimensions, their projectors are bounded above by the projector onto their span. The sum of the three fidelities is then at most two, strictly below \(T/3\).

For each independent triple \(J\), let \(V\) have the three unnormalized ray columns of norm \(\sqrt2\). The checker verifies \(\det V^*V=3\). Define
\[
 H=V^*V,\quad B=4H+(T-6)I,\quad C=4H+4(T-3)I,\quad
 Y=VC\,\mathrm{adj}(B),\quad D=2T(\det B)^2.
\]
Then \(D>0\) is the same for all independent triples, \(Y^*Y=DI\), and \(M=Y^*V\) is positive definite with all three diagonal entries equal to a positive \(d\) satisfying \(9d^2=2TD\). The exact identities and the three leading principal minor signs are checked in [polar.py](polar.py). Hence \(U=Y/\sqrt D\) is the unitary polar factor of \(V\).

The matrix \(Z=d VY^*/(2D)\) is positive definite since \(VY^*=YMY^*/D\). For each column \(v_i\) of \(V\), \(Z^{-1}v_i=2Y_i/d\). Consequently \(v_i^*Z^{-1}v_i/2=1\). This gives \(Z\succeq P_i\) with one-dimensional equality space spanned by \(Y_i\). Thus the sum of fidelities for the three labels is at most \(\operatorname{tr} Z=3d^2/(2D)=T/3\). Equality holds precisely for the polar projectors \(R_{J,i}=Y_iY_i^*/D\) with these labels. Each fidelity is \(T/9\).

## 2. A finite linear test

For any labeled basis form its tuple of compressed matrices
\[
  K_i=Q_i\sum_{j:\ell(j)=i}([u_j]-\alpha I)Q_i,
  \qquad [u]=uu^*.
\]
Let \(\mathcal K\) be the convex hull of these tuples. It is compact in finite dimension. Sufficiency is equivalent to intersection of \(\mathcal K\) with the product of the negative semidefinite cones on the complementary planes. Intersection gives the required bound by averaging for any costs. If there is no intersection, strict separation from the closed cone gives a tuple of positive semidefinite costs for which every basis has strictly positive loss. The functional has nonnegative coefficients in the positive semidefinite order because its supremum on the negative cone is finite.

The sum of the component traces is exactly the isotropic loss, which is nonnegative. At any intersection it must vanish. Hence all terms used with positive weight are polar projectors of independent triples, and every mean component is the zero matrix. Sufficiency is therefore equivalent to a nonnegative vector of sum one in the kernel of the matrix with columns
\[
  K_{J,i}=Q_i(R_{J,i}-\alpha I)Q_i\quad(i\in J),\qquad K_{J,i}=0\quad(i\notin J).
\]
Each block is traceless, since \(1-T/9=2\alpha\). Its real dimension is at most three. The checker uses the redundant Hermitian coordinates of \(72D K_{J,i}\) in the ambient space.


## 3. Exact distribution and classification

For \(S=\{0,1,2,3,4,6\}\) the following weights are \((a+bT+cT^2)/6816\). A string of three digits denotes a triple of distinct labels.

| Triples | \(a\) | \(b\) | \(c\) |
|---|---:|---:|---:|
| 013, 124, 346 | −1404 | 1698 | −194 |
| 014, 034, 123, 136, 146, 234 | −5388 | 7026 | −807 |
| 016, 023, 024, 046, 126, 236 | 6240 | −7026 | 807 |
| 026 | −7116 | 9378 | −1084 |
| 134 | 13032 | −14472 | 1666 |

The exact arithmetic uses \(T(T-6)^2=24,\ 31/4<T<194/25\). The cubic has no rational root and is irreducible. Signs use rational bisection. The complex arithmetic adjoins \(\omega\) with \(\omega^2+\omega+1=0\). Real Hermitian coordinates use coefficients of \(1,\omega\) in each complex off-diagonal entry. For a rank lower bound it suffices to find a nonzero minor after reducing \(T\) to 294 modulo the prime 1009. This substitution satisfies the cubic, and a minor that vanished in the real field would also vanish under the reduction.

[weights.py](weights.py) derives the displayed weights by selecting independent equations modulo 1009, expanding in the real cubic basis and solving the resulting rational system. [proof.py](proof.py) verifies the sum and signs and transports the weights by affine permutations of the nine points over \(\mathbb F_3\). For each of the 72 resulting supports the program checks **all** kernel equations over the exact field and a rank lower bound of 16 on the 17 columns. Thus the normalized kernel vector is unique. The proof does not require the permutations to have a separate unitary realization.

The other twelve six-label supports have eighteen independent polar columns of rank eighteen. Here “independent polar columns” refers to the eighteen triples of linearly independent rays. For sizes at most five the column rank always equals the column count, including empty column sets. Thus no such subset admits a normalized kernel vector. For larger sets, every independent triple lies inside a sufficient six-label subset of the set. This is checked by enumeration. Averaging the corresponding distributions gives strictly positive weights on every column. The dimensions of the polytopes of normalized distributions are consequently the following.

| Labels | Sufficient sets | Failing sets | Independent triples per sufficient set | Column rank | Affine dimension |
|---:|---:|---:|---:|---:|---:|
| 6 | 72 | 12 | 17 | 16 | 0 |
| 7 | 36 | 0 | 30 | 21 | 8 |
| 8 | 9 | 0 | 48 | 24 | 23 |
| 9 | 1 | 0 | 72 | 27 | 44 |

## 4. Equality in the cost inequality

Suppose \(S\) is sufficient and all basis losses are nonnegative. Every independent triple has positive weight in a common distribution with mean loss zero. Hence its polar basis attains minimum zero. Varying two orthogonal columns by a unitary rotation, with both real and imaginary mixing parameters, shows that
\[
  Y_i^*(A_i-A_j)Y_j=0
\]
for each pair of labels in that triple. A scalar shift does not affect the variation. The checker uses four real coordinates for each Hermitian matrix supported on \(Q_i\). With the same shift of indices as the original ray, take \(u=(1,\omega^b,0)\), \(z=(0,0,1)\). A real basis consists of \([u],[z],uz^*+zu^*,(1+2\omega)(uz^*-zu^*)\).

The stationarity system has modular rank \(4|S|-1\) for every sufficient subset. The common isotropic tuple satisfies the system by Section 1. It therefore spans the real kernel. Positivity forces the common scale to be nonnegative. Increasing visibility above \(v_H\) makes the minimum isotropic loss strictly positive. This proves sharpness.

## Replay

Run the exact verification with the standard library only. Keep the adjacent [cubic arithmetic module](../qutrit-hesse-local/verify.py).

~~~sh
python3 -IS proof.py
~~~

[Exact output](proof.log) includes the weights and all 511 nonempty subsets. [The weight derivation](weights.log) can also be run with python3 -IS weights.py.

The numerical discovery and derivative diagnostics use NumPy, SciPy and Clarabel. [The subset LP](distr.log) suggested the pattern. [The tangent singular values](grad.log) and [stationarity estimates](norms.log) are numerical diagnostics only. None is needed for the exact result.

~~~sh
export PYTHONPATH=../qutrit-six-residual-census:../qutrit-residual-shape-duals:../qutrit-tilted-residual-oracle:../qutrit-adaptive-filter-triples:../qutrit-triple-cost-continuum:../qutrit-triple-cost-pairs:../qutrit-pure-quadratic-envelope:../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python distributions.py
python gradients.py
python norms.py
~~~
