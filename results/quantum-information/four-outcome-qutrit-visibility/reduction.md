# Four outcomes without a common invariant line

The [angular proof](angular.md) certifies the pair tests obtained here. The other inputs are the [four-ray theorem](rays.md) and the [common-line proof](planar.md).

Set $\alpha=(1-V_*)/3$. A hypothetical failure gives positive costs annihilating the effects of an extreme optimizing measurement, with strictly positive shifted loss on every labelled basis, by the [separation argument](separation.md). Two effects of rank at least two share a ray, contradicting extremality by a two-sided transfer. A rank-three effect has zero cost and cannot occur. Total rank at most four is excluded by the cited theorem after splitting. Thus the ranks are $(2,1,1,1)$. Choose the first coordinate in the kernel of the rank-two effect, whose cost can be normalized to the first coordinate projector.

## Six real parameters

Write the ordinary column factors as $\sqrt{p_i}(1,r_i e_i)^T$ with $e_i$ unit in $\mathbb C^2$. One can assume $p_i>0$ by an arbitrarily small generic unitary change on the three column indices, preserving their sum of outer products. Rotate each ordinary cost with its ray, preserving strict loss by compactness. As in the binary test of the common-line proof, $r_i>.658$. The remaining relations are
$$
\sum_i p_i=1,\qquad \sum_i p_i r_i e_i=0,\qquad
T=\sum_i p_i r_i^2 e_i e_i^*\preceq I_2.
$$
The rank-two effect is $0\oplus(I_2-T)$. If $T$ is singular, dephasing the costs on a common invariant line preserves strict loss and the planar proof applies.

Also $\lambda_{\min}(T)<.381$. Otherwise, with $S=1\oplus T$, left multiplication by $S^{-1/2}$ turns the three column factors into an orthonormal basis. Its squared error on each contact is at most $((1-\sqrt{.381})/(1+\sqrt{.381}))^2<\alpha$. Indeed a new unit column $u$ has old ray $S^{1/2}u$, so project onto that ray or bound the squared distance to $2S^{1/2}u/(1+\sqrt{.381})$. This violates strict loss.

Order $p_i r_i$ decreasingly and write their ratios as $z,1,t$. Put $d=-\Re(e_1^* e_2)$. Up to a unitary and simultaneous complex conjugation, the following six real parameters determine the whole problem.
$$
(a_1,a_2,a_3,z,d,k),\quad a_i=1/r_i,\quad 1\le z\le 2d,\quad
1/2\le d<1,\quad 0\le k<1.
$$
Indeed $t=\sqrt{z^2+1-2zd}\in(0,1]$ and one can use
$$
e_1=(1,0)^T,\qquad
e_2=(-d+i k\sqrt{1-d^2},\sqrt{(1-k^2)(1-d^2)})^T,
\qquad e_3=-(z e_1+e_2)/t .
$$
For $l=(z,1,t)$, $N=\sum_i l_i a_i$, one has $p_i=l_i a_i/N$. The trace and determinant for the remaining spectrum checks are
$$
B=\frac{z r_1+r_2+t r_3}{N},\quad
D=\frac{(1-k^2)(1-d^2)z}{N^2}
\left(r_1r_2+\frac{(r_1+z r_2)r_3}{t}\right).
$$
The determinant follows by summing squared two-column minors. Test $0<(B-\sqrt{B^2-4D})/2<.381$ and $(B+\sqrt{B^2-4D})/2\le1$. All $a_i$ lie in $(0,1/.658)$, with $a_1,a_2>.658/4$ since $T\preceq I_2$ implies $l_i r_i\le N$.

## Exact matrix test on each tuple

Use $Q_i$ the orthogonal projector onto the complement of $(a_i,e_i)^T$ for ordinary labels, and $Q_f$ the first coordinate projector. For each of the 20 multisets $m$ of three labels introduce a weight $w_m\ge0$ summing to one and three positive semidefinite matrices $X_{m,j}$, each of trace $w_m$, summing over $j$ to $w_m I$. Put $L_i=\sum_{m,j:m_j=i}X_{m,j}$. The feasibility question is
$$
Q_i L_i Q_i\preceq \alpha\operatorname{tr}(L_i)Q_i\qquad\text{for every }i .
$$
By the balanced-triple argument in [cyclic.md](cyclic.md) the $L_i$ range over exactly the projective simulations. Feasibility contradicts strict loss by pairing with the complementary costs. Conversely, infeasibility strictly separates the compact convex image $(Q_i L_i Q_i-\alpha\operatorname{tr}(L_i)Q_i)_i$ from the product of negative semidefinite cones on the respective ranges. The separating matrices are positive semidefinite complementary costs with strict loss. These certify nonsimulation of the original depolarized tuple since its shifted loss is zero. Thus universal feasibility on this domain suffices for the four-outcome lower bound.

For a cheaper sufficient test keep only three multisets $ffi,ffj,fij$ for a chosen ordinary pair. Up to unitary and conjugation, this depends only on the two radii, $-\Re(e_i^* e_j)$ and $k$. Indeed the imaginary part on each pair in absolute value equals $k\sqrt{1-(\Re(e_i^*e_j))^2}$ by the real linear dependence of the three transverse directions. These are precisely the multisets that suffice in the planar angular proof. No necessity is asserted for the restricted test.
