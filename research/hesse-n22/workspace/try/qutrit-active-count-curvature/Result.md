# Active assignments at a hypothetical first failure

**Exact analytic result.** Suppose the universal qutrit threshold $v$ is strictly below $v_H=(1+4\cos(\pi/9))/6$. At the endpoint one can select $6\le n\le9$ independent rank-one projectors $P_i=[r_i]$ and physical weights $u_i>0$ with $\sum u_iP_i=I$. There are positive semidefinite rank-two costs $A_i$ with $A_ir_i=0$. Put
\[
 s_i=\operatorname{tr}A_i,\qquad B=\max_i s_i,\qquad
 G_i=A_i-\tfrac{1-v}{3}s_i I .
\]
Let $N$ range over the nonnegative integer vectors summing to three. Let $\ell_N$ be the minimum cost of a labelled orthonormal basis with those counts, using $G_i$ for each column with label $i$. All $\ell_N\ge0$. Call $N$ active if $\ell_N=0$.

Then $u$ lies in the **interior in the entire sum-three hyperplane** of the convex hull of the active counts. In particular there are at least $n$ different active multisets. For every nonempty proper subset $S$ of the labels, some active count uses $S$ strictly more than $u(S)$ times and another strictly less. For instance, for six weights all equal to $1/2$, every pair occurs together in an active assignment if no repeats are active. This requires at least six active triples. With only distinct triples, each of the six labels needs at least three triples to meet its five partners.

## Selection at the endpoint

The [unrestricted lower bound](../qutrit-residual-compression/Result.md) gives $v\ge763/1000$. The endpoint is feasible by compactness for each finite measurement. Apply [separation](../qutrit-joint-envelope/Result.md) along failing visibilities decreasing to $v$ from below $v_H$. At each step take a vertex of the kernel-ray resolution polytope, so there are at most nine positive weights. Set the largest cost trace to one. The basis using a maximum-price kernel ray and two columns of any label $j$ gives $s_j(1-2\alpha)>\alpha$, where $\alpha$ is the current one-minus-visibility divided by three. Thus limiting prices are positive. Take a convergent subsequence at fixed count, discard zero weights and again choose a vertex to ensure independence. Continuity gives the claimed nonnegative basis losses. The [pure-cost theorem](../qutrit-pure-anchor-polynomials/Result.md) excludes rank one, the [five-contact theorem](../qutrit-six-filter-deletion/Result.md) excludes $n\le5$, and the [reducible theorem](../qutrit-flagged-jung/Result.md) excludes a disconnected nonorthogonality graph. Indeed each of the last two gives feasibility at strictly higher visibility for the relevant test, and increasing visibility increases each basis loss strictly. For the reducible theorem, evaluate the same $G_i$ on the more visible effects to obtain strictly negative total cost. The graph statement follows since mutually orthogonal component spans in dimension three would include a one-dimensional component.

## A quantitative price inequality

For any real vector $c$ set $b=\max c_i-\min c_i$, $X=\sum_i u_i c_iP_i$ and
\[
 V(c)=\sum_i u_i c_i^2-\operatorname{tr}X^2
 =\sum_{i<j}u_i u_j\operatorname{tr}(P_iP_j)(c_i-c_j)^2 .
\]
Then
\[
 \boxed{\quad\max_N\{c\cdot(N-u)-\ell_N\}\ \ge\
 \frac{V(c)}{vB+b} .\quad} \tag{1}
\]
In fact the inequality holds for any resolving frame with $A_i r_i=0$, $B>0$, and any universally feasible positive visibility $v$ with the corresponding $G_i$. Activity and nonnegativity are needed only for its applications below.

Write $W$ for the $n$ by three isometry whose rows are $\sqrt{u_i}r_i^*$, $P=WW^*$ and $C=\operatorname{diag}c$. For any isometry $W'$ use the POVM of its row outer products $E'_i$. Feasibility applied with scores $G_i-c_iI$ gives
\[
 \max_N\{c\cdot(N-u)-\ell_N\}
 \ge \operatorname{tr}C(W'W'^*-P)-v\sum_i\operatorname{tr}A_i E'_i .
\]
This uses depolarization of $G_i$ to $vA_i$. Since the original rows annihilate the costs, the sum after $v$ is at most $B\|W'-W\|_F^2$.

Let $Z=(I-P)CW$, so $\|Z\|_F^2=V(c)$. Use $W(t)=\exp(t(ZW^*-WZ^*))W$. Its initial velocity is $Z$, its speed squared is $V(c)$, and $W''(t)=-W(t)Z^*Z$. Consequently $f(t)=\operatorname{tr}C W(t)W(t)^*$ has $f'(0)=2V(c)$ and
\[
 f''(t)=2\operatorname{tr}(W'(t)^*CW'(t))-2\operatorname{tr}(W(t)^*CW(t)Z^*Z)\ge -2bV(c).
\]
Here primes in the derivative formula denote differentiation. The chord length is at most the path length. Substitution of $t=1/(vB+b)$ proves (1).

For nonconstant $c$, connectedness gives $V(c)>0$. Apply (1) with $\epsilon c$ for sufficiently small $\epsilon>0$. The finitely many inactive counts each have a positive gap, so an active count must have $c\cdot(N-u)>0$. Separation in the sum-three hyperplane proves the interior statement.

## Cost of crossing a count bound

Take a nonconstant direction $c$ and a wall $k\ge c\cdot u$. Put $h=k-c\cdot u$. If $V(c)>bh$ then
\[
 \min_{c\cdot N>k}\frac{\ell_N}{c\cdot N-k}
 \le\frac{vB h}{V(c)-bh} .\tag{2}
\]
Indeed for any positive $t$ strictly above the right side, (1) for $tc$ exceeds $th$. A count realizing the maximum must cross the wall and have ratio below $t$. Pass to the limit. For $c=1_S$, $V(c)=\operatorname{tr}(X(I-X))$. For two weights $u_i=u_j=49/100$ and squared overlap at most $1/4$, $V(c)\ge7595/20000$. Even though the sum is below one, the bound with $k=1$ forces a low-cost assignment using the pair or repeats.

The active-count condition concerns all minimizing assignments. It does not assert that a particular mixture simulating the target gives positive mass to all of them. These constraints do not close N22.


[Second variation for matrix perturbations](Matrix.md) gives a separate, conditional test. To reproduce the elementary numerical example and the six-label combinatorial check, run `python3 -IS check.py` from this folder. See [check.log](check.log). The price argument itself is analytic.
