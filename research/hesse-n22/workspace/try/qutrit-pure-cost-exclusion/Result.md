# Five outcomes above the Hesse visibility

**Exact computer-assisted theorem.** Every qutrit POVM with at most five outcomes admits projective simulation at visibility $V=79313/100000$. For every such tuple $E$, a convex mixture of labelled orthonormal bases gives the effects
$$
 V E_i+\alpha\operatorname{tr}(E_i)I,\qquad \alpha=(1-V)/3=20687/300000.
$$
This includes arbitrary effect ranks and biased traces. It implies the result at $v_H=(1+4\cos(\pi/9))/6$. Indeed $t_H=3+6v_H>6$ solves $t_H(t_H-6)^2=24$, and $t=3+6V>6$ satisfies the strict reverse of $t(t-6)^2\le 24$. Visibility can be reduced by mixing with the trivial randomized measurement.

The new step treats the six spectral slots of a maximizing POVM with ranks $(2,1,1,1,1)$. Six unrestricted contacts and the full qutrit Hesse conjecture remain open.

## Reduction

Use the [separating-cost argument](../qutrit-three-quarters/Result.md#1-reduction-to-nine-slots). In brief, a strict separating score tuple $H_i$ would give an extreme input POVM maximizing $\sum_i\operatorname{tr}(D_V(H_i)E_i)$, since the maximizers form a compact face. The dual minimizes $\operatorname{tr} T$ subject to $T\succeq D_V(H_i)$. Here $D_V(H)=VH+\alpha\operatorname{tr}(H)I$. Strict feasibility on both sides gives optimal dual slacks $A_i=T-D_V(H_i)\succeq0$ with $A_i E_i=0$. Inverting $D_V$ shows that every basis of projections $R_b$ with every assignment of labels $i_b$, repetitions allowed, must have strictly positive loss
$$
 \sum_{b=1}^3 \operatorname{tr}\big((A_{i_b}-\alpha s_{i_b} I)R_b\big)>0,\qquad s_i=\operatorname{tr} A_i.
$$
A zero cost is impossible by constant assignment. Discard unused effects. Two effects of rank at least two would contain a common ray in their ranges. Adding a sufficiently small multiple of its projection to one and subtracting it from the other, in both directions, contradicts extremality. A rank-three effect is impossible because its cost vanishes. When the total rank is at most five, spectral splitting and the [five-contact theorem at $397/500$](../qutrit-support-descent/Result.md) contradict strict loss at $V<397/500$.

Only one case remains. The rank-two effect $B$ has a nonzero cost proportional to a rank-one projector $Z$. Normalize all costs by its trace so this cost is $Z$, and write the other four effects as $u_iP_i$ with $P_i$ rank one. Thus
$$
 0\le u_i\le1,\quad B=I-\sum_i u_iP_i\succeq0,\quad BZ=0,\quad A_iP_i=0,\quad s_Z=1.
$$
The certificate below uses only these hypotheses and strict loss. It allows duplicated labels or rays. On assigning a kernel direction of one cost to itself and both remaining columns to another, one gets $s_j\le R s_i$ for all costs, where $R=1/\alpha-2$. In particular $s_i\le R$. Put $x_i=\operatorname{tr}(P_i Z)$. Giving a single column to $i$ and both others to the cost $Z$ gives an unshifted minimum at most
$$
 1+s_i-\lambda_{\max}(Z+s_iP_i)
 =\tfrac12\left(1+s_i-\sqrt{(1-s_i)^2+4s_ix_i}\right)
$$
by $A_i\preceq s_i(I-P_i)$. Strict loss forces this to exceed $\alpha(2+s_i)$. Squaring and using AM–GM gives the [pure-cost bound](../qutrit-pure-contact/Result.md)
$$
 x_i<1-\alpha(3-4\alpha)-2\alpha\sqrt{2(1-\alpha)(1-2\alpha)}<\xi=637415/10^6 .
$$
Since $\sum_i u_ix_i=1$, the sum $s=\sum_i u_i$ lies in $[39/25,3]$.

## The conditional calculation

Use the uniform average over the 12 ordered pairs of distinct slots. Denote the two projectors by $X,Y$, their weights by $u,v$, and the pure cost by $Z$. In this calculation indices $0,1,2$ refer to the first cost, second cost and $Z$, respectively. Set
$$
 r=\operatorname{tr}(XY),\quad x=\operatorname{tr}(XZ),\quad y=\operatorname{tr}(YZ),\quad
 W=I-uX-3vY,\quad h=\operatorname{tr}(XW),\quad H=I-Z.
$$
With the first slot fixed, the average over the second replaces $W$ by $B$, $h$ by $\operatorname{tr}(XB)$ and $u+3v$ by $s$. For each closed interval $[l,b]$ of the certificate, assume $l\le s\le b$. Then
$$
 \max(0,2-b)H\preceq B\preceq \min(1,3-l)H.
$$
Indeed $0\preceq B\preceq H$ and the two eigenvalues on the plane sum to $3-s$.

The verifier accumulates three Hermitian score matrices $S_i$. An insertion $(i,M)$ means adding $M$ to $S_i$ and also inserting its copy under the exchange of the first two slots, including the exchange of weights. The functional is $\sum_i\operatorname{tr}(A_i S_i)$ with $A_2=Z$. The free positive target coefficient $\delta$ inserts $(2,\delta I)$ and contributes $2\delta$. All coefficients in this discussion can be measured in the integer units of the file.

* In **zero_terms**, the factors $\operatorname{tr}(ZW)$, $\operatorname{Re}\operatorname{tr}(XWZ)$ and $WZ+ZW$ have conditional mean zero. Multipliers depend only on $u,X,Z$, and these terms pair only with the first cost or $Z$. Both orientations have zero full average.
* In **positive_terms**, the matrices $W,H-W,tH-W$ for $t=\min(1,3-l)$ have positive semidefinite conditional means. The same holds for the scalar factors $h,1-x-h,t(1-x)-h$ and the two interval slacks $b-u-3v,u+3v-l$. The optional lower eigenvalue inequality uses $h-(2-b)(1-x)$ when $b<2$. The remaining factors $\xi-x$, $1-ux-vy$ and $I-vY$ are nonnegative or positive semidefinite pointwise. Only the pointwise terms use extra multipliers depending on the second choice. All scalar multipliers here are nonnegative products of $x,1-x,u,1-u,v,1-v$. The matrix factors paired with scalar inequalities are $I,Y,Z$ or $H$ as specified in the verifier.

## Positive matrix polynomials and basis losses

Write $P_i=q_iq_i^*$ locally for $X,Y,Z$ and $G_{ij}=q_i^*q_j$. A block is a real symmetric positive definite matrix $C$ in lower triangular order. The list of vectors consists of monomials in the six off-diagonal entries of $G$ times $q_i$, or times $n_i=\overline{q_{i+1}\times q_{i+2}}$ with cyclic indices. Scalar blocks use the monomials alone. Thus $\sum C_{ab}f_a f_b^*$ is positive semidefinite, with scalar results multiplied by $I$. The checker expands each normal outer product by the alternating tensor identity. With $(p,q)=(i+1,i+2)$ and $(c,d)=(j+1,j+2)$ modulo three, it is
$$
 n_i n_j^*=\operatorname{cof}_{ij}(G)I-q_cq_p^*G_{qd}
 +q_cq_q^*G_{pd}+q_dq_p^*G_{qc}-q_dq_q^*G_{pc}.
$$
Each block also has a factor from $1,1-r,1-x,1-y,\det G$ and one weight factor. The latter is a product from $\{u^2,u(1-u),(1-u)^2\}$ and its $v$ counterpart, or one of
$$
 (1-u)(1-v)-uvr,\quad 1-ux-vy,\quad u(\xi-x),\quad uv(\xi-x),\quad u(1-r)(1-vr).
$$
The first two follow from $uX+vY\preceq I$ by taking the determinant of the complementary two-column Gram matrix and by evaluating on the pure ray. Also $u+v+2-l\ge0$ when $l>2$ because the remaining two weights are at most one each. The optional upper factor $b-u-v$ is nonnegative. Write $M$ for the resulting matrix.

The four channels below include the exchanged copy in every case.

* **S** inserts $(i,M)$, a nonnegative contribution.
* **R** requires $M=mI$. It inserts $(i,M)$ and $(j,-M/R)$, valid by the trace ratio.
* **B** inserts $(i,(1-2\alpha)\operatorname{tr}(M)I-M)$ and $(j,M-\alpha\operatorname{tr}(M)I)$. Diagonalize $M$ and assign each single eigenvector to $j$ and its complementary plane to $i$. The contribution is a nonnegative sum of binary losses.
* **T** collects $M$ in $T_i$ and inserts $(i,M-\alpha\operatorname{tr}(M)I)$. The following correction bounds the possible negative contribution.

A triple of positive semidefinite matrices with a common trace $c$ and sum $cI$ is a positive mixture of triples from orthonormal bases. For $c>0$ normalize to one. If all three ranks are at least two, the supported traceless perturbations have total real dimension at least nine. Their sum lies in a space of dimension eight, so there is a nonzero two-sided perturbation with sum zero. At an extreme point one matrix therefore has rank one and is a projection. The other two are complementary on the remaining plane and diagonalize together. Their trace constraints give a convex combination of the two assignments in that eigenbasis. The case $c=0$ is immediate.


## Exact residual bound

Put $\tau=\operatorname{tr} T_2$, $L=\sum T_i-\tau I$, $r_i=\operatorname{tr} T_i-\tau$, and $\bar r=\sum r_i/3$. Let $\sigma_L$ bound $\|L\|$ and $\sigma_r$ bound all $|r_i|$. Define
$$
 D_i=-L/3+(\bar r-r_i)I/3,\qquad
 e=(\sigma_L+2\sigma_r)/3 .
$$
Then $\sum D_i=-L$, $\operatorname{tr} D_i=-r_i$ and $0\preceq D_i+eI\preceq 2eI$. Thus $T_i+D_i+eI$ form a positive triple of the preceding type with common trace $\tau+3e$. Its loss is nonnegative. Subtracting the added terms costs at most $2e(2R+1)$ since $\sum s_i\le2R+1$. The averaged functional is consequently at least $2\delta-2e(2R+1)$.

Every monomial has modulus at most one. For matrix expressions, $I$ and $q_i q_j^*$ have operator norm one. The verifier bounds residuals by absolute sums of coefficients. It first reduces any scalar multiple of $I$ containing $G_{01}G_{12}G_{20}$ by
$$
 (\det G)I=Q\,\operatorname{adj}(G) Q^*,\qquad Q=[q_0\ q_1\ q_2],
$$
valid also by continuity when $Q$ is singular. Reduction terminates because each replacement in the scalar part removes at least one of the three directed edges. For $S_0,S_1$ it drops outer products with the corresponding cost's kernel ray on either side. Let $\sigma_0,\sigma_1$ be these two bounds and let $\sigma_2$ bound the scalar $\operatorname{tr}(Z S_2)$. The functional is at most $R(\sigma_0+\sigma_1)+\sigma_2$ pointwise. The exact contradiction in each band is
$$
 2\delta-2e(2R+1)-R(\sigma_0+\sigma_1)-\sigma_2>0.
$$

## Verification and scope

[replay.py](replay.py) uses integers and rational numbers only. It checks all Gram matrices by fraction-free elimination with positive pivots and checks the signs of the other coefficients. Its polynomial exponents use base 64. Each input monomial has total degree at most eight, the two monomials together at most 16. The normal outer products, geometry, weight and trace operations add fewer than 16 degrees. Determinant reduction never increases total scalar degree. No exponent can carry between digits.

The nine closed intervals consist of $[1.56,2.2]$ followed by eight intervals of width $0.1$ up to $3$. There are 41,048 positive definite Gram matrices. In the [exact log](exact.log) the smallest certified lower gap after dividing by the stored coefficient scale is at least $950685962/10^{12}$. It is a certificate margin, not an increment in visibility. The [audit](audit.log) checks the normal expansion on three exact systems and rejects five mutations. The [earlier five-contact replay](contact5.log) supplies the remaining case.

Use the standard library with assertions active. Run these commands from this directory.

~~~sh
python3 -IS replay.py
python3 -IS audit.py
python3 -IS ../qutrit-support-descent/replay.py ../qutrit-support-descent/v5.gz 397/500 5
~~~

The [numerical discovery record](../qutrit-pure-gram/Result.md) includes unsuccessful larger intervals. The standalone proof reads no solver output other than the nine integer data files. The numerical exporter [pack.py](pack.py) can use any positive diagonal shifts that give valid certificates.
