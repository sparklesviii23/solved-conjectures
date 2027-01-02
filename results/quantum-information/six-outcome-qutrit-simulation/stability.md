# A quantitative exclusion above the minimum determinant

**Theorem.** Let $\sum_{i=1}^6 a_i[u_i]=I_3$ be a resolution by unit rays of positive weights. If
$$
D_{ijk}=|\det(u_i,u_j,u_k)|^2\le M=89/200=.445
$$
for all triples, then after a common unitary transformation and a relabelling one can match the six rays with the [two trines at equality](max-volume.md) so that each matched squared overlap exceeds $1-.0093$. Thus any strict separating six-ray contact system at $.79313$ or the Hesse visibility must have a triple with $D_{ijk}>.445$. This last assertion follows by the [simulation near equality](double.md), which permits a loss of $.01427$ in each overlap.

The argument first locates the two almost dependent triples, then tightens the weight estimates using their partition. All decimal constants in the proof stand for rationals. Run `python3 -IS check_stability.py` for the numerical comparisons.

## Endpoint estimates

We use the projection and merging argument of [the maximum determinant proof](max-volume.md), now at several anchors. Write $h=\max a_i$. There we proved $h<.518$ under the present determinant cap, since the lower bounds increase with $h$ and already exceed $M$ at $.518$. Every weight is therefore above $3-5\cdot.518=.410$.

Fix an anchor $i$. There are five nonzero projections $v_j$ in $u_i^\perp$ for $j\ne i$. Indeed four or fewer would give $1\le6Mh^2$, impossible. The planar resolution polytope must have constraint rank four, or the minimum-mass endpoint would give a determinant at least $3/(3-a_i)^2>M$. Thus the polytope is a segment. Randomly select its endpoints with probabilities giving the physical vector on average. Denote the endpoint by $b$ with mass $S_b=\sum b_j$, and put $S=3-a_i$. Merge two coordinates $j,k$ vanishing at opposite endpoints and let $c$ be the merged physical vector. Define
$$
E=e_2(c)-1/M,\qquad e_2(c)=\sum_{l<m}c_lc_m.
$$

Change the endpoint law by multiplying probabilities by $S_b/S$. Under this law put $q=b/S_b$ and let $Q$ be its merged version. Their expectations are the physical vectors divided by $S$, before and after merging respectively. Also $\mathbb E(1/S_b)=1/S$. Cauchy–Binet at the endpoint gives $\sum_{l<m}q_lq_mD_{ilm}=1/S_b^2$ and merging preserves $e_2(q)$. Since $2e_2(Q)=1-\|Q\|^2$, we obtain
$$
\frac{2E}{S^2}
=\mathbb E\|Q-c/S\|^2
+\frac{2}M\operatorname{Var}(1/S_b)
+\frac{2}M\sum_{l<m}\mathbb E(q_lq_m)(M-D_{ilm}).            \tag{1}
$$
In particular $E\ge0$.

Suppose all weights are between $B$ and $H$ and $E\le E_*$. Set
$$
p_0=\frac{B-\sqrt{2E_*}/2}{2H},\qquad
\rho=\max\left(\frac{2E_*}{B^2},
\frac{\sqrt{2E_*}}{B}\sqrt{\frac{1-p_0}{p_0}}\right).
$$
We will use positive $p_0$ and $\rho<1$. Every pair $l,m$ other than the merged pair satisfies
$$
S^2\mathbb E(q_lq_m)\ge (1-\rho)a_la_m.
$$
For two unmerged coordinates this follows by bounding the absolute covariance by $2E_*/S^2$. If $l$ belongs to the merged pair, it is positive at exactly one endpoint, of new probability $P$. On that endpoint it equals the merged coordinate. By Cauchy–Schwarz applied to that coordinate and the endpoint indicator,
$$
a_l\le 2HP+\sqrt{2E_*P(1-P)}\le2HP+\sqrt{2E_*}/2.
$$
Thus $P\ge p_0$. On that same endpoint $Sq_m\ge a_m-\sqrt{2E_*(1-P)/P}$ by the two-point variance formula. Multiplying by $a_l$ proves the assertion.

On the other hand Cauchy–Binet at the physical vector gives exactly
$$
\sum_{\{l,m\}\ne\{j,k\}}a_la_m(M-D_{ilm})=ME+a_ja_kD_{ijk}.
$$
The sum runs over unordered pairs excluding the anchor. By (1) its left side is at most $ME/(1-\rho)$. Consequently, with $\eta=ME_*/(B^2(1-\rho))$,
$$
D_{ijk}\le\eta\rho,\qquad D_{ilm}\ge M-\eta\quad(\{l,m\}\ne\{j,k\}).       \tag{2}
$$

## The missing triples partition the labels

Put $E_0=9/4-1/M<.00281$. At a heaviest anchor the merged vector has three coordinates bounded by $h$ and sum $3-h$. Thus $E\le9h(1-h)-1/M\le E_0$. In fact each of the three unmerged coordinates is at least $h-E_0/(3-5h)$. Moving mass from the merged coordinate to fill the three up to $h$ increases $e_2$ by at least $3-5h$ per unit, since the donor remains at least $3-4h$ throughout.

Take each of these three labels as another anchor. The same maximization gives
$$
E\le 9h(1-h)-1/M+3h(h-a_i)\le E_0(1+3h/(3-5h))<.0135 .
$$
Apply (2) to all four anchors with $B=.410,H=.518,E_*=.0135$. We have $\rho<.591$, $\eta<.088$, $\eta\rho<.053$. Each anchor belongs to one triple of determinant below $.053$ and every other incident triple has determinant above $M-.088$. Two distinct small triples cannot meet at any label. Otherwise Cauchy–Binet at that label gives $1\le h^2(8M+2\cdot.053)<1$. Since the four anchors require at least two triples, these form a partition into triples $A,B'$ with a heaviest label in $A$. All three labels of $B'$ are among the four anchors.

## Improving the bounds

For a set of labels $G$ abbreviate $s_G=\sum_{i\in G}a_i$ and write $e_2(G)$ for the second elementary sum of their weights. At each anchor in $B'$ the merged pair consists of the other two labels of $B'$. Therefore averaging $E$ over those three anchors gives
$$
0\le e_2(A)+\tfrac23s_A s_{B'}-1/M
\le E_0-u-u^2/3,\qquad u=s_{B'}-3/2.
$$
At the heaviest anchor, with $v=h-1/2$, the corresponding estimate is
$$
0\le e_2(B')+(s_A-h)s_{B'}-1/M
\le E_0+u/2-2u^2/3-(3/2+u)v.
$$
The first bound gives $u\le E_0$. For $u<0$ use $v\ge-u/3$ in the second to get $u\ge-E_0$. The second bound also gives $v\le E_0$, using $u/2-2u^2/3\le (1/2+u)E_0$ on this range. With $q_*=.00282$ both triple masses are in $[1.5-q_*,1.5+q_*]$ and all individual weights in $[b_*,h_*]=[.5-3q_*,.5+q_*]$, by subtracting the two other weights in the same triple.

Use (2) again with $B=.485,H=.503$. At the heaviest anchor $E<.00282$. At some anchor of $B'$ the average estimate gives $E<.00564$. These bounds give
$$
D_A<.0012,\qquad D_{B'}<.0037 .
$$
Write $a_J=\prod_{i\in J}a_i$. The total weighted shortfall over triples meeting both groups is bounded by
$$
\begin{aligned}
\sum_{J\ \mathrm{mixed}}a_J(M-D_J)
&=M(e_2(A)s_{B'}+e_2(B')s_A)-1+a_A D_A+a_{B'}D_{B'}\\
&\le ME_0+h_*^3(.0012+.0037)<.00188 .
\end{aligned}
$$
Here we used Cauchy–Binet for all six vectors and $e_2(G)\le s_G^2/3$, giving an upper bound $s_A s_{B'}\le9/4$ on the mixed mass.

## Recovering the coordinates

Let $S_G=\sum_{i\in G} a_i[u_i]$ for the two groups. Their sum is identity. The smallest eigenvalue of each is below $l=.00097$. Indeed the determinant is at most $h_*^3\cdot.0037$ and the largest and second eigenvalues are at least $.49,.24$, respectively, by the trace and the upper bound one. This first bounds the smallest by $l_0=h_*^3\cdot.0037/(.49\cdot.24)$. The complementary operator then shows that the largest is at least $1-l_0$ and the second is at least $.5-q_*-l_0$. Dividing the determinant by these improved bounds gives the claim.

Use the common eigenbasis with coordinate zero the middle eigenvalue, coordinate one the largest eigenvalue of $S_A$, coordinate two that of $S_{B'}$. For $u_i$ in either group write $c_i,d_i,f_i$ for its squared magnitudes on the middle, its own large coordinate, and the other large coordinate respectively. Thus $f_i\le l/b_*<.002$.

Let $G$ be the opposite group. By the pair projection identity from the determinant proof,
$$
u_i^*S_Gu_i=s_G(1-M(3-a_i))+M\sum_{j\in G}a_j^2
+\sum_{j\in G}\sum_{k\notin\{i,j\}}a_ja_k(M-D_{ijk}).
$$
The final term lies between zero and twice the mixed shortfall divided by $b_*$. The middle sum of squares is between $s_G^2/3$ and $s_G^2/3+3(h_*-b_*)^2/4$ by the interval variance bound. The resulting expectation is between $.1577$ and $.1762$. The middle eigenvalue of $S_G$ lies within $q_*+l$ of $1/2$. Consequently
$$
.307<c_i<.356,\qquad .642<d_i<.693.
$$
Indeed for the lower bound on $c_i$ subtract at most $l+.002$ from $.1577$ before dividing by $.5+q_*+l$. For the upper bound divide $.1762$ by $.5-q_*-l$.

Rephase each column so its central coordinate is positive. Within each triple the own-coordinate phases $\zeta_i$ satisfy $\sum a_i\sqrt{c_i d_i}\zeta_i=0$ by diagonality. The three coefficients are between $.226$ and $.241$, using $d_i=1-c_i-f_i$. The cosine of each pairwise phase difference is therefore between $-.561$ and $-.431$ by the law of cosines. In detail the cosine $(z^2-x^2-y^2)/(2xy)$ is increasing in $z$ and decreasing in $x,y$ on this range of lengths. Align one phase in each group to one. The other two have opposite imaginary signs, each of magnitude between $.827$ and $.903$. Hence their squared distances to the corresponding cube roots are at most $.069^2+.040^2<.0064$.

The two main magnitudes differ from $1/\sqrt3,\sqrt{2/3}$ by less than $.024,.017$ respectively. By separating radial and angular errors, the squared vector distance to the matched trine column is less than
$$
.024^2+.017^2+.0064+.002<.0093.
$$
The squared distance to its complex line can only be smaller. This proves the theorem.
