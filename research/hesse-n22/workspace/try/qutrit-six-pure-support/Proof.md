# Five ordinary rays and one pure cost

All scalar comparisons in this note are at $V=79313/100000$, $\alpha=20687/300000$, $R_*=1/\alpha-2$, $\xi=637415/10^6$.

## Hypotheses

Assume a qutrit resolution
$$
 B+\sum_{i=1}^5 u_i P_i=I,\qquad P_i=q_i q_i^*,\qquad \|q_i\|=1,\quad u_i>0,\quad B\succeq 0.
$$
Write $s=\sum u_i=3-\operatorname{tr} B$. Suppose there are costs $Z=zz^*$, $\|z\|=1$, and $A_i\succeq0$ with $ZB=0$ and $A_iP_i=0$. The trace of the pure cost is normalized to one. The other prices $s_i=\operatorname{tr}A_i$ are free. A rank-two effect $B$ forces its nonzero complementary cost to have this form. A zero cost wins by constant assignment.

Assume for contradiction that every assignment to a basis has strictly positive loss with cost matrices $A-\alpha\operatorname{tr}(A)I$. Binary assignments give the ratio bound $s_i\le R_* s_j$ for all costs including the pure one. In fact assign a kernel vector of $A_j$ to $j$ and both perpendicular columns to $i$. They have total unshifted cost at most $s_i$. Assigning both perpendicular columns to $Z$ and optimizing the remaining direction for $A_i\preceq s_i(I-P_i)$ gives
$$
 \frac{1+s_i-\sqrt{(1-s_i)^2+4s_ix_i}}2>\alpha(2+s_i),\qquad x_i=\operatorname{tr} P_i Z.
$$
Squaring and applying AM–GM gives $x_i<1-\alpha(3-4\alpha)-2\alpha\sqrt{2(1-\alpha)(1-2\alpha)}<\xi$. Since $1=\sum u_i x_i$, necessarily $s>1.56$.

The [arbitrary five-outcome theorem](../qutrit-five-outcome-796/Result.md) implies $u_i>259/2000$ for every ordinary label. Indeed deleting any one effect of norm at most $259/2000$ leaves an operator of condition number at most $2000/1741$. The filter estimate in that proof applies to the remaining effects of any ranks. The same argument excludes $\|B\|\le259/2000$. In particular $s<2.8705$. The [arbitrary four-outcome theorem](../qutrit-four-outcomes-830/Result.md) and its filter estimate likewise imply $u_i+u_j>0.3868$ on distinct ordinary labels.

## Two-ray calculation

Uniformly sample one of the 20 ordered pairs of distinct ordinary labels. Use indices $0,1,2$ locally for the first ordinary label, the second and the pure cost. Denote the projectors by $X,Y,Z$ and the ordinary weights by $u,v$. Let
$$
 x=\operatorname{tr}XZ,\quad y=\operatorname{tr}YZ,\quad r=\operatorname{tr}XY,\quad
 W=I-uX-4vY,\quad h=1-u-4vr,\quad H=I-Z.
$$
Conditional on the first ordinary label the means of $W,h,u+4v$ are $B,\operatorname{tr}(XB),s$ respectively. On a closed band $l\le s\le b$, the two eigenvalues of $B$ on $H$ lie in $[\max(0,2-b),\min(1,3-l)]$. Put $t=\min(1,3-l)$.

The remaining coefficient conventions and the proof of the ternary correction are those of the [four-ordinary-label argument](../qutrit-pure-cost-exclusion/Result.md#the-conditional-calculation). Here the conditional count is **four**, since there are five ordinary labels. In particular the code inserts a term together with its exchanged copy. The functional is $\sum \operatorname{tr}(A_i S_i)$ with $A_2=Z$.

* Signed coefficients multiply $\operatorname{tr}(ZW)$, $\operatorname{Re}\operatorname{tr}(XWZ)$ and $WZ+ZW$, which have zero conditional means. They are paired with the first cost or the pure cost and use only first-label multipliers. The target contributes $2\delta$.
* Nonnegative scalar coefficients use the conditional inequalities $0\preceq B\preceq tH\preceq H$, $0\le\operatorname{tr}(XB)\le t(1-x)$, $\operatorname{tr}(XB)\ge(2-b)(1-x)$ when $b<2$, and the band inequalities on $s$. They also use the pointwise bounds $x<\xi$, $1-ux-vy\ge0$ and $I-vY\succeq0$. The multipliers are products of nonnegative endpoint factors. The exact ordered lists are in the functions zero_terms and positive_terms of the checker.
* A positive matrix block is a sum $\sum_{ij}C_{ij} f_i f_j^*$ with $C$ positive definite by integer elimination. The $f_i$ are directed inner-product monomials times a column, a conjugated cross product, or the scalar one. Scalar results multiply the identity. The optional factors $1-r,1-x,1-y,\det G$ are Gram minors, where $G$ is the three-ray Gram matrix. All expansions are specified in the linked four-ordinary-label proof. Weight factors include $u^k(1-u)^{2-k}v^j(1-v)^{2-j}$, $(1-u)(1-v)-uvr$ from $uX+vY\preceq I$, $1-ux-vy$, $u(\xi-x)$, $uv(\xi-x)$, $u(1-r)(1-vr)$ and, if $b<2$, $b-u-v$. The optional additional factors are described below.
* **S** uses the nonnegative pairing with a cost. **R** uses the ratio inequality with a scalar block. **B** for a positive matrix $M$ pairs $(1-2\alpha)\operatorname{tr}(M)I-M$ and $M-\alpha\operatorname{tr}(M)I$ with two costs. This averages a repeated and a single label over the spectral decomposition of $M$. **T** collects $M$ as one ternary slot and pairs $M-\alpha\operatorname{tr}(M)I$ with that cost.

## Positive kernels on the perpendicular plane

The additional terms use all five ordinary directions. Put $w_i=Hq_i$, $a_i=HP_i z$. For a pair put
$$
 m=|w_i^*w_j|^2=r-2\operatorname{Re}\operatorname{tr}(XYZ)+xy,\quad
 g=(1-x)(1-y),\quad t_{ij}=a_i^*a_j,\quad d=\operatorname{Re}t_{ij}=\operatorname{Re}\operatorname{tr}(XYZ)-xy.
$$
Thus $|t_{ij}|^2=xym$. The following six real kernels have positive semidefinite Gram matrices.
$$
 1,\quad 2m-g,\quad 6m^2-6mg+g^2,\quad d,\quad (3m-2g)d,\quad 2d^2-xym .
$$
For the second, doubled traceless projections of $w_iw_i^*$ give the Bloch inner product, with radial factor $\|w_i\|^2$. For the third, if the unit Bloch inner product is $c$, the kernel is $g^2(3c^2-1)/2$. Use the traceless symmetric squares in real dimension three. The fourth and sixth are real Gram matrices of $a_i$ and $a_i^{\otimes2}$.

For the fifth, in $\operatorname{Sym}^2\mathbb C^2\otimes\overline{\mathbb C^2}$ let $L$ contract the second and third indices. Then $LL^*=3I/2$ by the symmetric projection. Apply the projection $I-2L^*L/3$ to $a_i\otimes w_i\otimes\bar w_i$. The tensor is symmetric in its first two indices since $a_i$ is parallel to $w_i$. Its contracted vector is $\|w_i\|^2 a_i$. Three times the real Gram matrix of the projected tensors is $(3m-2g)d$. All formulas extend to zero vectors.

For each kernel $K$ take a positive definite real coefficient matrix on functions $f(u,x)$ drawn from $1,x,x^2,u,ux,ux^2$. In the uniform average over distinct pairs the insertion corresponding to $f_1,f_2$ is
$$
 f_1(u,x) f_2(v,y)K_{ij}
 +\frac14 f_1(u,x)f_2(u,x)K_{ii}.
$$
Each diagonal value is restored four times, so the resulting quadratic form has nonnegative mean by the Gram property. The code pairs these terms with the pure cost using $\operatorname{tr}Z=1$. The symmetrized insertion supplies both orientations. No individual off-diagonal entry is assumed nonnegative.

## Bernstein coefficients and residual

On $a=259/2000\le u\le1$ the three nonnegative functions
$$
 \frac{(1-u)^2}{(1-a)^2},\qquad
 \frac{2(1-u)(u-a)}{(1-a)^2},\qquad
 \frac{(u-a)^2}{(1-a)^2}
$$
sum to one. Their products with the three corresponding functions of $v$ give nine more allowed weight factors. During discovery the geometric matrices at different nodes can be optimized independently. The final verifier expands everything in monomials, including these products, and checks the actual residual.

For the three collected matrices $T_i$ put $\tau=\operatorname{tr}T_2$, $L=\sum T_i-\tau I$, $r_i=\operatorname{tr} T_i-\tau$, $\bar r=\sum r_i/3$ and $D_i=((\bar r-r_i)I-L)/3$. If $e\ge\max\|D_i\|$, then $T_i+D_i+eI$ are positive with common trace $\tau+3e$ and sum $(\tau+3e)I$. This is a positive mixture of unit-trace ternary POVMs and hence of labelled bases by the supported perturbation argument in the linked proof. Its loss is nonnegative.

The checker evaluates two bounds. It can leave the uncorrected cost coefficients in place and charge $2e(2R_*+1)$ for the additions. It can instead add $D_i+\alpha r_i I$ to each cost coefficient and charge $Ve(2R_*+1)$ for the remaining constant. Here $\operatorname{tr}D_i=-r_i$. For either option the absolute cost residual is charged after removing kernel terms, reducing scalar determinants and using $\sqrt x,\sqrt y\le4/5$ for pure-ray inner products. Each remaining monomial is bounded in operator norm by the product of those bounds. A positive final margin means $2\delta$ exceeds both charges together for the better option. That contradicts strict loss.
