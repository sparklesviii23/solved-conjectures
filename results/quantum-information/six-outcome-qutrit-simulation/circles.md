# Two circles with arbitrary phase distributions

**Theorem.** Take any finite distributions $p_{ji}$ on complex phases $\xi_{ji}$, one distribution for each $j=1,2$, such that $\sum_i p_{ji}\xi_{ji}=0$ in each group. Let $k_1,k_2\ge0$ sum to one. The qutrit measurement
$$
E_{ji}=p_{ji}[\sqrt{k_j}\,e_0+\xi_{ji}e_j],\qquad [u]=uu^*,
$$
is projectively simulable at visibility
$$
v=\frac{1+\sqrt5}{4}=0.80901699\ldots .
$$
Each group lies on a circle in a different projective line, with a shared coordinate. The group sizes, weights, phases and the two radii are unrestricted subject to the given equations. The statement also allows $|\xi_{ji}|\le1$ if each block of $E_{ji}/p_{ji}$ keeps diagonals $k_j,1$ and uses $\sqrt{k_j}\,\xi_{ji}$ as its lower-left entry. Indeed split a point of the disk into a mixture of phases and merge their classical labels afterwards.

This gives a direct simulation for an unbounded family of measurements, including arbitrary three-plus-three phase triples. The [exact two-trine result](double.md) is sharper at equal radii and uniform trines.

## A planar ingredient

For one of the distributions suppress the group index. In the plane the effects
$$
p_i\begin{pmatrix}1&\bar\xi_i\\ \xi_i&1\end{pmatrix}
$$
are projectively simulable after multiplying the off-diagonal by $W=\sqrt3/2$. Here is a proof to include the nonuniform case. Test arbitrary Hermitian scores $S_i=\alpha_i I+u_i\cdot\sigma$ in Pauli coordinates. Subtract a common scalar from every score so the best labelled projective measurement scores zero. Testing a pair $i,j$ along the direction of $u_i-u_j$ gives
$$
\alpha_i+\alpha_j+|u_i-u_j|\le0
$$
also for repeated labels. Thus $R_i=-\alpha_i\ge0$. The planar projections $w_i$ of $u_i$ have pair distances at most $R_i+R_j$. There is a common point of the closed disks centered at $w_i$ with radii $2R_i/\sqrt3$. This is immediate if a radius vanishes. Otherwise minimize the maximum of distance divided by radius. At a positive minimum the directions to active centers surround the origin, since an open semicircle would allow a simultaneous decrease. By planar convexity at most three active directions suffice. Two make an angle of at least $120$ degrees. If the minimized factor is $l$, their squared distance is at least $l^2(R_i^2+R_j^2+R_iR_j)$, so $l\le2/\sqrt3$.

Subtract the common point from each $w_i$. This leaves the total score invariant by mean zero of the phases. Each individual weighted score is then nonpositive by $W\,2R_i/\sqrt3=R_i$. Separation from the compact convex hull of labelled projective measurements proves the ingredient.

## Constructing the three-dimensional bases

Exchange groups so $k=k_1\ge1/2$ and let $r=k_2=1-k$. Use
$$
a=(1-v)/3,\quad X=\min(a(1+r),r/2),\quad Z=k-a(1+k).
$$

With probability $k$, take a **single** group-two column, sampling its index $i$ with probability $p_{2i}$. With $\xi=\xi_{2i}$ use
$$
u=(x,y\eta,z\xi),\qquad
x^2=\frac{X+a(2k-1)}k,\quad
y^2=\frac{a(1+r)-X}k,\quad z^2=\frac Zk,
$$
using nonnegative square roots. The phase $\eta$ is independent and uniform on the three cube roots of unity. These squared entries sum to one. In the complementary plane run the planar simulation with the group-one phases, transporting its two columns by the isometry
$$
V=\begin{pmatrix} I_2-ww^*/(1+z)\\ -\xi w^*\end{pmatrix},
\qquad w=(x,y\eta)^T .
$$
Indeed $V^*V=I_2$ and $V^*u=0$. The basis columns in this plane take group-one labels.

With probability $r$ interchange the groups, in the coordinate order center, group two, group one. Now use $x'^2=X/r$, $y'=0$ and $z'^2=1-X/r$. Omit this event if $r=0$.

For clarity, in a single event before weighting by its probability, the single label's averaged matrix divided by its probability within the group has diagonal $(x^2,y^2,z^2)$ and center-to-own coherence of magnitude $xz$ with phase as prescribed. The pair group's averaged matrix per label, again dividing by its within-group probability, has diagonal $(1-x^2,1-y^2,1-z^2)$. These terms come from $VV^*=I-[u]$. To see the coherence, let $B=I_2-ww^*/(1+z)$. The off-diagonal planar matrix transported by $V$ contributes only the prescribed center-to-own coherence, with coefficient
$$
W B_{00}B_{11}
=W\left(z+\frac{x^2y^2}{(1+z)^2}\right)\ge W z .
$$
The diagonal terms linear in $\eta$ vanish, as does the conjugate coherence term involving $\eta^2$. The terms coupling to the last row vanish by mean zero of $\xi$. In the last diagonal the off-diagonal contribution also averages to zero. This proves the claimed averaging without requiring a second-moment condition on the input phases.

## Matching probabilities and coherences

For the first group the resulting diagonal, in the order center, own, other, is
$$
\left(k(1-x^2)+X,\ k(1-y^2)+r-X,\ k(1-z^2)\right)
=(vk+a(1+k),\ v+a(1+k),\ a(1+k)).
$$
The second group's diagonal follows by subtracting from identity, or by the same calculation with roles exchanged. Thus all diagonals match the noisy effects $vE_{ji}+a\operatorname{tr}(E_{ji})I$.

It remains to check the two coherence bounds
$$
\begin{aligned}
W\sqrt{k Z}+\sqrt{X(r-X)}&\ge v\sqrt{k},\\
W\sqrt{r(r-X)}+\sqrt{(X+a(2k-1)) Z}&\ge v\sqrt r .
\end{aligned}
$$
They hold on $0\le r\le1/2$. Run `python3 -IS check_circles.py` for direct rational interval checks with integer square roots on 2,048 equal subintervals. The only possible endpoint equality is handled as follows. Where $X=r/2$, the first inequality follows from
$$
\tfrac32(1-a)\sqrt{k}\le v+\sqrt{3Z/4}.
$$
Indeed $v^2=3(1-2a)/4$ and $1-2a-Z=(1-a)r$, so rationalizing and cancelling $r$ gives this sufficient test. At $r=0$ the original first inequality is equality. For interval evaluation $X$ and $r-X=\max(r/2,r-a(1+r))$ are both nondecreasing. All checks use the displayed lower bounds on the coherences.

Finally we can reduce the two coherences independently by conjugating the entire randomly labelled basis by $\operatorname{diag}(1,\epsilon_1,\epsilon_2)$ with independent random signs of suitable means. This keeps the diagonal statistics unchanged, and completes the simulation. $\square$
