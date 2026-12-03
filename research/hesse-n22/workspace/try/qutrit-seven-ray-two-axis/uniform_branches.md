# Exact all-cost branches of the two-axis rotation rule

**Exact.** The first results use the unrotated polar starting bases. The two-trine continuum uses genuine two-column unitary rotations from these bases. Each bound holds for every complex, positive semidefinite cost supported on its ray's orthogonal plane. None of these branches requires a strict repeated-label loss.

## A squared-volume identity bound for every seven-ray geometry

**Exact global result.** For every seven-ray geometry with a witness of condition number $\le2$, some positive-weight triple satisfies
$$
 D_{ijk}=|\det[q_i,q_j,q_k]|^2\ge\frac{49}{144}.
$$
Its unweighted polar basis has sum of assigned squared fidelities **greater than 2.50372**. Thus every such geometry passes at **visibility 0.75186** for equal isotropic plane costs. At $3/4$ this also covers all costs with $\max_i\|Y_i\|_{\rm op}\le(1/4)/(3-2.50372)\min_i\operatorname{tr}Y_i$. This strengthens the predecessor's 0.7501 estimate without an interval cover or an assumption of real rays.

**Exact proof.** Write $S=\sum_i w_iP_i$, $\sum_iw_i=1$, and $h_i=q_i^*S^{-1}q_i$. For a fixed $i$, project all other rays into $q_i^\perp\cong\mathbb C^2$. If the compressed rank-one matrix for ray $j$ has qubit Pauli representation $(a_jI+b_j\cdot\sigma)/2$, then $a_j\ge0$, $b_j\in\mathbb R^3$, $\|b_j\|=a_j$, and
$$
 D_{ijk}=\tfrac12(a_ja_k-b_j\cdot b_k).
$$
A zero projection has $a_j=0$, $b_j=0$. Consequently the real matrix $M_{jk}=\sqrt{w_jw_k}D_{ijk}$, indexed by $j,k\ne i$, is traceless, has positive index at most one, and has negative index at most three. For every $i$, $\sum_{jk}w_jw_k D_{ijk}=2\det(S)h_i>0$ by differentiating Cauchy–Binet in $w_i$ before normalization. The matrix therefore has one positive eigenvalue $p$. Its negative eigenvalues sum to $-p$ and their squares sum to at least $p^2/3$. Taking a Rayleigh quotient on $(\sqrt{w_j})_{j\ne i}$ gives the conditional squared-volume bound
$$
\sum_{j,k}w_jw_k D_{ijk}^2=\operatorname{tr}(M^2)
\ge\frac43\left(\frac{2\det(S) h_i}{1-w_i}\right)^2 .
$$
Because $\sum_i w_i h_i=3$, Cauchy–Schwarz gives $\sum_i w_i h_i^2/(1-w_i)^2\ge9/\sum_i w_i(1-w_i)^2$. Jensen gives $\sum_i w_i(1-w_i)^2\le(6/7)^2$, since $w_i\le\lambda_{\max}(S)\le1/2$ and $t(1-t)^2$ is concave on $[0,1/2]$. Finally the ordered mean of $D$ is $6\det S$. Its $D$-weighted mean is at least
$$
\frac{\sum_{ijk}w_iw_jw_kD_{ijk}^2}{6\det S}
\ge\frac{8\det S}{\sum_i w_i(1-w_i)^2}
\ge\frac{49}{144},
$$
using $\det S\ge1/32$ at the inclusive cutoff. This proves the claimed positive-weight maximum. Moreover the conditional version can be multiplied by any nonnegative trace cost at label $i$ and summed. It retains label dependence as a constraint for the proposed volume-weighted directional estimate.

For the polar conclusion, let the singular values of the three-column unit ray matrix have sum $u$ and squared sum three. For fixed $u$, their maximal product occurs with the two smaller singular values equal. At an interior extremum at least two are equal by Lagrange multipliers, and the product under the mean constraint is larger when the two smaller entries coincide. Equivalently for entries of fixed mean and variance the centered product is positive for two smaller repeated entries and negative for two larger repeated entries. The boundary product vanishes. In the maximizing pattern $(t,t,\sqrt{3-2t^2})$, $0\le t\le1$, both sum and product are increasing. At $t=62596/100000$ the squared product is still below $49/144$, while $u^2/3>2.50372$. Since the sum of squared polar diagonal fidelities is at least $u^2/3$, the claim follows. With trace-one isotropic costs the total loss is below $(3-2.50372)/2$. Each unit cost trace contributes $(1-v)/3$ of allowance.

## A diagonally conditioned triple

**Exact statement.** Suppose some three rays have unit column matrix $A$ and admit a positive diagonal scaling $D$ such that $H=DA^*AD$ has condition number at most $78/25$. For the three corresponding columns of $U=\operatorname{polar}(A)$ at visibility $3/4$, every admissible cost has nonnegative payoff. More precisely, every column has squared sine to its assigned ray at most $0.083290$, strictly below $1/12$. The other four rays and their costs are arbitrary.

Let $G=A^*A$. Rescale $H$ to have spectrum in $[1,k]$, where $k=78/25$. Its diagonal is $D^2$. The scalar inequality $(x-1)(k-x)/x\ge0$ gives $H+kH^{-1}\preceq(k+1)I$, hence
$$
(G^{-1})_{ii}=H_{ii}(H^{-1})_{ii}\le (k+1)^2/(4k).
$$
For $C=(H-I)/(k-1)$ one has $0\preceq C\preceq I$ and $C\preceq3\operatorname{diag}(C)$. The second inequality follows by Cauchy–Schwarz on the three Gram vectors of $C$. Thus $\operatorname{diag}H\succeq I+(k-1)C/3$ and $H\preceq b\operatorname{diag}H$ for $b=3k/(k+2)$, by the scalar eigenvalue inequality on $[0,1]$. Consequently $G\preceq b I$.

Let $X$ have the spectral distribution of $G$ at a coordinate $i$. It satisfies $EX=1$, $X\le b$, $E(1/X)\le(k+1)^2/(4k)$. Put $a=8/(3k+5)$, $u=\sqrt a$, $v=\sqrt b$ and $l=uv/(u+2v)$. For $0<t\le v$ the polynomial $(t-u)^2(v-t)(t+l)$ is nonnegative. Its linear coefficient vanishes, and its cubic coefficient is $2u+v-l>0$. Divide by that coefficient and by $t^2$. This gives
$$
 t\ge A_0+B_0t^2+C_0/t^2,qquad C_0=-u^2vl/(2u+v-l)<0,
$$
with equality at $t=u,v$. A variable supported on $a,b$ with mean one has reciprocal mean $(k+1)^2/(4k)$, because $(1-a)(b-1)/(ab)=(k-1)^2/(4k)$. Taking expectations in the minorant with $t=\sqrt X$ shows $E\sqrt X$ is at least its value for that two-point law. There the value is $(1+\sqrt{ab})/(\sqrt a+\sqrt b)$. Therefore the squared sine loss for each assigned column is
$$
1-|\langle q_i,Ue_i\rangle|^2
=1-[(\sqrt G)_{ii}]^2
\le\frac{(1-a)(b-1)}{(\sqrt a+\sqrt b)^2}
<\frac1{12}.
$$
For every $Y_i\succeq0$ supported on $q_i^\perp$, its loss on that column is at most this squared sine times $\operatorname{tr}Y_i$. Summing gives the payoff claim.

**Exact consequence at the inclusive conditioning cutoff.** Given a witness $S=\sum w_iP_i$ with $\kappa(S)\le2$, take any triple $T$. If the other four have total operator norm at most $(14/39)\lambda_{\min}(S)$, the remaining operator has condition number at most $2/(1-14/39)=78/25$. Its spectrum agrees with that of the diagonally scaled Gram matrix. This covers every admissible three-supported witness, including repeated or zero-weight additional rays.

## Every near-tight four-supported witness

**Exact statement.** If the seven rays contain a positive four-ray reweighting with condition number at most $131/125=1.048$, one ordinary polar triple pays for every admissible cost at $3/4$. For an exactly tight four-ray reweighting, the guarantee improves to $7/9$. The other three labels can be arbitrary. The tight threshold $7/9$ below concerns our column-loss guarantee and can be attained by an individual polar column of the real tetrahedron.

**Exact proof at tightness.** Whiten the weighted four-column matrix to a matrix $V$ satisfying $VV^*=I$. Its Gram matrix is $I-zz^*$ for a unit vector $z\in\mathbb C^4$. Write $x_i=|z_i|^2$. Drop an index with largest $L=x_i\ge1/4$. The weighted triple Gram becomes $I-z_Tz_T^*$ with spectrum $(1,1,L)$. For the three normalized remaining columns form $G_T$ by dividing each row and column of this Gram by its diagonal square root. Direct inversion gives
$$
(G_T^{-1})_{ii}-1=x_i(1-L-x_i)/L,\qquad \lambda_{\max}(G_T)\le1/(1-L).
$$
For $1/4\le L\le1/3$, the first expression is at most $1-2L$ because $0\le x_i\le L\le(1-L)/2$. The scalar moment minorant in the first section applies with inverse excess $R=1-2L$, upper endpoint $b=1/(1-L)$ and $a=(b-1)/(b(1+R)-1)=L/(1-L)$. It gives the column loss bound
$$
 \frac{L(1-2L)}{(1-L)(1+\sqrt L)^2}\le\frac{2}{27}.
$$
After clearing denominators the last inequality factors as $(2\sqrt L-1)^2(13L+12\sqrt L+2)\ge0$. If $1/3\le L\le2/5$, the inverse excess is at most $(1-L)^2/(4L)\le1/3$ and $b\le5/3$. The moment bound at these two upper endpoints is still strictly less than $2/27$. If $L\ge2/5$, the scaled triple has condition number at most $5/2$ and the first section gives strictly less than $2/27$. Thus the stated visibility is $1-3(2/27)=7/9$. Three-supported tight witnesses give an orthogonal triple directly.

**Exact proof for $S$ of condition number $k\le131/125$.** The true rays are obtained by applying $S^{1/2}$ to the whitened unit rays and renormalizing them. Common scaling lets us assume $I\preceq S\preceq kI$. One may use the common upper bound $k=131/125$ throughout the proof. If $L\ge2/5$, the true scaled triple has condition number at most $k/L<78/25$. Otherwise let $G'$ be its unit-column Gram in the true geometry. From the norm bound on $S$ and the lower bound on each transformed column norm we have $\lambda_{\max}(G')\le k/(1-L)$.

For an original unit column $p$ and its dual column $p^\#$ satisfying $\langle p,p^\#\rangle=1$, the per-column inverse diagonal is $\|p^\#\|^2=1+R_i$. After moving the columns, it equals $\|S^{1/2}p\|^2\|S^{-1/2}p^\#\|^2$. Put $h=p^\#/\|p^\#\|$, and $P=pp^*$, $J=hh^*$. Applying arithmetic–geometric mean with scales $S/\sqrt{k}$ and $\sqrt{k}S^{-1}$, the inequality $kS^{-1}\preceq(k+1)I-S$, and the eigenvalues $\pm\sqrt{1-|\langle p,h\rangle|^2}$ of $P-J$ on their span, gives
$$
2\|S^{1/2}p\|\,\|S^{-1/2}h\|
\le(k+1+\operatorname{tr}[S(P-J)])/\sqrt{k}
\le(k+1+(k-1)\sqrt{1-|\langle p,h\rangle|^2})/\sqrt{k}.
$$
The moved inverse diagonal is at most $[(k+1)\sqrt{1+R}+(k-1)\sqrt R]^2/(4k)$ whenever $R\ge R_i$. Use the decreasing bound $R=1-2L$ for $L\le1/3$, and $R=(1-L)^2/(4L)$ for larger $L$. These choices agree at the join. The verifier partitions $[1/4,2/5]$ into 750 closed intervals. On each it takes the spectral upper bound at the right endpoint and the inverse upper bound at the left endpoint, then applies the same two-point moment minorant. Outward rational arithmetic gives squared column loss at most $0.083316<1/12$ on the whole interval. These bounds apply to every feasible four-supported reweighting and every admissible cost.

## The full complex Hesse tubes

**Exact statement.** Suppose, after one unitary and label matching, each of seven projectors differs by operator norm at most $1/180$ from a seven-ray Hesse subset. The rotation rule reaches $3/4$ on that entire region for every admissible cost. This also applies to nearby geometries for which no conditioning cutoff is assumed.

**Exact proof.** Use the positive mixture of 22 distinct polar triples attaining $v_H>0.7931$ in the [Hesse certificate](../qutrit-seven-ray-universal-075/hesse-sharp.json). For each used unit-column matrix $A$, $A^*A$ has characteristic polynomial $x^3-3x^2+9x/4-3/8$. This polynomial increases up to $1/2$ and is negative at $(12/25)^2$, so $\sigma_{\min}(A)>12/25$. Choose perturbed unit-column phases by positive inner products and let $A'$ denote the resulting matrix. If $\delta=1/180$, every column displacement is at most $1.001\delta$, from $\|q'-q\|^2=2(1-\sqrt{1-\|P'-P\|^2})$. Hence $\|A'-A\|_F\le e=1.733(1.001)\delta$ and $\sigma_{\min}(A')>12/25-e$. For polar factors $U,U'$ one has
$$
\|U'-U\|_F\le\frac{2\|A'-A\|_F}{\sigma_{\min}(A')+\sigma_{\min}(A)}\le\eta=\frac{2e}{24/25-e}.
$$
Indeed $\operatorname{Re}\operatorname{tr}[(U-U')^*A]\ge(\sigma_{\min}A)\|U-U'\|_F^2/2$ by positivity of $I-\operatorname{Re}(U'^*U)$. Adding the swapped inequality and using Cauchy–Schwarz yields the bound. Phase alignment preserves the projective columns.

Keep the reference mixture masses, replacing each polar triple by the polar triple on the perturbed rays. Let $X_i$ stack all columns used for label $i$ multiplied by the square roots of their mixture weights, with total squared Frobenius norm $m_i$. Define $X_i'$ analogously and $K_i=I-P_i$. The reference mixture gives $\|K_i X_i\|_{\rm op}\le\sqrt{m_i(1-v_H)/3}$. Comparing the two matrices yields
$$
\|K_i'X_i'\|_{\rm op}
\le\sqrt{m_i}\left(\sqrt{(1-v_H)/3}+\delta+\eta\right).
$$
The squared parenthesis is less than $0.083205<1/12$. Thus the moved mixture meets the simultaneous leakage bound on every label. At least one of its polar starting bases has nonnegative payoff against any chosen cost.

## Two trines sharing one axis, at every admissible symmetric latitude

**Exact statement.** Write $\omega=e^{2\pi i/3}$. Suppose six of the seven rays, up to a common unitary and individual phases, are
$$
q_{1,j}=\sqrt x\,e_0+\sqrt{1-x}\,\omega^j e_1,\qquad
q_{2,j}=\sqrt x\,e_0+\sqrt{1-x}\,\omega^j e_2,\qquad j=0,1,2.
$$
For **every** $1/5\le x\le1/2$, the two-axis rule achieves visibility **at least $19/25=0.76$** for every admissible cost, with completely arbitrary seventh ray. The six-ray equal weight operator has eigenvalues $(x,(1-x)/2,(1-x)/2)$, covering both endpoints of the inclusive conditioning cutoff. This is the entire latitude interval on which the six-ray core can be reweighted to condition number at most two, by averaging any feasible weighting over the symmetry group. A seventh ray could restore feasibility at other latitudes.

**Exact symmetry reduction.** Use only the six core labels and average the given costs over the group of independent third-root phase rotations on $e_1,e_2$ and the exchange of these two axes. This can only decrease the maximum available payoff, since each translated labelled basis still belongs to the rule. All averaged costs have the same trace $s$. When $s=0$ the payoff is identically zero on those labels. Otherwise rescale to common trace one. At each ray its stabilizer rotates the unused coordinate by $\omega$. Thus the averaged plane cost is a convex combination, with the **same** coefficient at every label, of the projectors onto
$$
n_{a,j}=\sqrt{1-x}\,e_0-\sqrt x\,\omega^j e_a
\quad\text{and}\quad
e_{3-a}.
$$
It suffices to find a basis paying for both endpoint costs. Its full group orbit then contains a successful basis against the original unsymmetrized costs.

**Exact uniform verification.** Use the triple of labels $(1,0),(1,1),(2,0)$. Partition the latitude interval into 150 closed cells of width $1/500$. At each rational midpoint $x_0$, the archive supplies a rounded polar factor, its rounded positive factor, a column pair and a rounded $2\times2$ unitary. The exact starting basis is the actual polar factor of the unit columns at the true $x$. Use the unitary polar correction of the rounded two-axis rotation. Each midpoint rotation is chosen independently of the cost and reused throughout that cell. The checker verifies a rigorous payoff greater than $3/125$ at visibility $3/4$ at every midpoint for **both** pure cost endpoints.

All matrix checks use rational arithmetic over $\mathbb Q(\sqrt{-3})$ and outward square-root enclosures. If $U_0$ is the rounded midpoint polar matrix, $\|U_0^*U_0-I\|_F<10^{-8}$ bounds its distance from its unitary polar correction by the same number. The checker verifies $H\succ0.3I$, $\|H\|_F<2$, and the residual of $U_0H$ against the exact normalized columns, including square-root error. For a unitary $V$ and $H\succeq h I$, $\|\operatorname{polar}(A)-V\|_F\le2\|A-VH\|_F/h$ by the polar variational inequality. The certified unitary after rotating differs from the rounded product by less than $2\cdot10^{-6}$ in Frobenius norm. Each vector in the rounded endpoint cost differs by less than $2\cdot10^{-14}$ from its exact unit vector. The checker subtracts $10^{-4}$ from the rounded sum of three scores. This covers all three squared amplitudes, since per-column amplitude error is below $3\cdot10^{-6}$ and the exact amplitude is at most one.

To interpolate, each moving unit ray and each moving unit cost vector has derivative norm at most $1/(2\sqrt{x(1-x)})\le5/4$. The triple matrix $A(x)$ has $|\det A|^2=3x(1-x)^2\ge3/8$ and squared column norms sum to three, so $\sigma_{\min}(A)>2/5$. The polar difference estimate from the Hesse section therefore gives $\|U(x)-U(x_0)\|_F\le\sqrt3(5/4)|x-x_0|/(2/5)$. Right multiplication by the same exact rotation preserves this estimate. A rank-one unit-projector change has operator norm bounded by the phase-aligned column displacement. Consequently the three-score change is bounded by
$$
\left[3(5/4)+\sqrt3\cdot\sqrt3(5/4)/(2/5)\right]|x-x_0| < 14|x-x_0|.
$$
The true payoff at $3/4$ exceeds $3/125-14/1000=1/100$ everywhere. Increasing visibility from $3/4$ to $19/25$ subtracts exactly $1/100$ from the three-score sum at unit common trace. The strict positive margin proves the claim without any residual assumption. [Standalone certificate](uniform_trines.pyz) · [Isolated replay and mutation log](uniform_trines.log) · [Rational replay source](uniform_trines.py) · [Numerical construction of the rotations](uniform_fit_trines.py)

**Exact independent perturbations.** The same construction gives $3/4$ if each of the six projectors is moved independently by operator norm at most $1/1000$, uniformly over the entire latitude interval, after the common unitary and matching. Indeed the orbit of the certified rotated basis is a simultaneous simulator at $19/25$. Its score on any cost equals the base score on the group-averaged costs. Its plane leakage is therefore at most $2/25$ per unit of mass for every label. Keep its masses and two-column rotations, recomputing each starting polar factor on the perturbed triple. For $\delta=1/1000$ its Frobenius change is bounded by $\eta=2e/(4/5-e)$, $e=1.733(1.001)\delta$, using $\sigma_{\min}>2/5$. The stacked-column argument from the Hesse section bounds the moved leakage per unit of mass by $(\sqrt{2/25}+\delta+\eta)^2<1/12$. The checker verifies this bound with outward rounding. This tube includes nonsymmetric cost tuples and nonsymmetric geometric perturbations.

~~~sh
seven_dir="$PWD/try/qutrit-seven-ray-two-axis"
(cd /tmp && python3 -IS "$seven_dir/uniform_trines.pyz")
(cd /tmp && python3 -IS "$seven_dir/uniform_trines.pyz" --mutations)
~~~

## A geometry-only test for a single rotation

**Exact.** Given any nonsingular triple and one of its four starting bases, fix the starting column $u_k$ with its assigned ray $q_k$. For $r=11/12$ suppose $|\langle u_k,q_k\rangle|^2\ge r$. Project the other rays into the unfixed plane, yielding columns $z_i,z_j$ with squared norms $m_i,m_j$. There is a two-axis rotation simultaneously reaching squared fidelity at least $r$ on all three assigned rays **if and only if**
$$
 m_i\ge r,\qquad m_j\ge r,\qquad
 |\det[z_i,z_j]|+\sqrt{(m_i-r)(m_j-r)}\ge r .
$$
Take the determinant in any orthonormal coordinates on the plane. To see the equivalence, the first free column must lie in two closed projective angular balls. Their centers are $z_i$ and the orthogonal complement of $z_j$, and their radii are $\arccos\sqrt{r/m_i}$ and $\arccos\sqrt{r/m_j}$. The balls intersect exactly when the center distance is at most the sum of those radii, by the shortest geodesic between the two centers. The cosine of their distance is $|\det[z_i,z_j]|/\sqrt{m_i m_j}$. Expanding the cosine of the sum gives the criterion. Each successful choice pays separately for every cost by the squared-sine estimate.

**Float diagnostic.** Among the previous 426 archived configurations, 255 have a nonsingular start and fixed axis passing this test with minimum inequality slack exceeding $10^{-10}$. The other 171 miss the criterion. It is a sufficient test for the full cost-dependent rule, which may choose a different basis for each admissible cost, or trade slack between labels. Hesse illustrates that distinction. [Saved choices and margins](uniform_rotation_screen.json) · [CPU reproduction with NumPy, SciPy and the existing solver environment](uniform_rotation_screen.py)

## Isolated replay

**Exact.** Replay the predecessor archive to verify the Hesse mixture. The new script checks all rational cutoffs, upper and lower square-root rounding, the tail implication, and the final tube margin. Five mutations alter the global fidelity threshold, the triple condition threshold, the interpolation polynomial, the four-supported condition threshold, and the tube radius. The symbolic arguments above justify the dimension, spectral model and interpolation between the checked endpoints.

~~~sh
seven_dir="$PWD/try/qutrit-seven-ray-two-axis"
(cd /tmp && python3 -IS "$seven_dir/../qutrit-seven-ray-universal-075/verify_seven.pyz")
(cd /tmp && python3 -IS "$seven_dir/uniform_verify.py")
(cd /tmp && python3 -IS "$seven_dir/uniform_verify.py" --mutations)
~~~
