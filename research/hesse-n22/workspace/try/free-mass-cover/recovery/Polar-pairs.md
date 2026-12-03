# A sharp-enough default when one cost trace is small

Fix trial visibility $v$ in dimension three and put $\alpha=(1-v)/3$. Normalize $\sum p_i s_i=1$, where $\sum p_iP_i=I/3$, $s_i=\operatorname{tr} A_i$, $A_iP_i=0$. Let $m=\min_i s_i$. The following bound uses actual qutrit projective bases and holds without any condition on the phases of the rays.

Sample ordered labels $i,j$ proportionally to $p_i p_j(1-x)$, with $x=\operatorname{tr}(P_iP_j)$. Each sampled slot has marginal $p_i$ because $\sum_jp_j(1-x)=2/3$. Take the two columns of the polar orthogonalization of the sampled unit vectors on their plane and report $i,j$. Report a least-trace label on its orthogonal line. The population of either plane column perpendicular to its own intended ray is
$$
\ell(x)=\frac{1-\sqrt{1-x}}2.
$$
This follows by squaring the diagonal entries of the square root of the two-column Gram matrix. The cost for column $i$ is $\ell(x)\operatorname{tr}(A_iP_j)/(1-x)$. Collinear pairs have zero sampling mass. The mean complementary line projector is $I/3$. Indeed $(1-x)N_{ij}$ is the outer product of the unnormalized two-vector exterior product, identified with the normal line by conjugate Hodge duality. On summing the independent labels its entries are the cofactors of $\sum p_iP_i$ times two, giving $2I/9$ before division by $2/3$. Thus the default column costs $m/3$ in expectation.

Write $y=\operatorname{tr}(A_iP_j)/s_i$. The two plane columns together cost $3\sum_{i,j}p_i s_i p_j y\ell(x)$. We have $x+y\le1$ because $A_i/s_i\preceq I-P_i$. For $t\in[0,1]$ the function $g(t)=(1-t)\ell(t)$ is concave, with second derivative $-3/(8\sqrt{1-t})$ in the interior. Hence
$$
 \sum_{j\ne i}p_j y\ell(x)
 \le \sum_{j\ne i}p_j(x+y)g\bigl(x/(x+y)\bigr)
 \le \tfrac13\ell\bigl((1-3p_i)/(2-3p_i)\bigr).
$$
Use the zero extension when $x+y=0$. The two sums of $p_jx$ and $p_jy$ off the diagonal are $1/3-p_i$ and $1/3$. Define $f(p)=(1-1/\sqrt{2-3p})/2$. The complete strategy therefore has surplus at least
$$
 2\alpha-vm/3-\sum_i p_i s_i f(p_i).
$$
This gives a second necessary inequality on every putative counterexample, including cases in which the minimum-trace label has arbitrarily small physical weight.

At $v=7/10$ a failing binary test requires $m\le s_i\le 8m$. Let $S=\sum_i p_i^2s_i$ and $r=\sqrt8$. By Cauchy–Schwarz,
$$
 (1+mr)^2\le S\sum_i(s_i+mr)^2/s_i\le9S m(1+r)^2.
$$
The last summand is convex in $s_i$ and takes the same value at both endpoints. By AM–GM, $S\ge4r/[9(1+r)^2]$. Concavity gives the rational tangent $f(p)\le a-bp$ where $a=1/2-3q/4+q^3/2$, $b=3q^3/4$ and $q$ is the positive inverse square root at the tangency point. Taking $q=53/70$ and using $99/35>\sqrt8$ in the decreasing lower bound for $S$ proves strictly positive surplus for $m\le27/80$. The rational arithmetic is included in the recovery verifier. For larger $m$ the unaveraged tangent gives additional constraints on the physical weights and cost traces.

## A stronger bound from both binary orientations

For $v=7/10$, write $B_i=A_i-(1-v)s_i I/3$. If all binary projective assignments fail, minimizing over all spectral projectors for $B_i-B_j$ gives $\lVert B_i-B_j\rVert_1<v(s_i+s_j)$. Put $x=\operatorname{tr}(P_iP_j)$, $a_{ij}=\operatorname{tr}(A_iP_j)$ and $y=(a_{ij}+a_{ji})/(s_i+s_j)$. Pairing $B_i-B_j$ against $P_j-P_i$ gives $a_{ij}+a_{ji}$. Thus $y\le v\sqrt{1-x}$. Positivity also gives $y\le1-x$.

For ordered pairs of different labels, set $\omega_{ij}=p_i p_j(s_i+s_j)/2$. Tightness gives $\sum\omega_{ij} x=1/3-S$ and $\sum\omega_{ij} y=1/3$. The two plane columns have total mean cost $3\sum\omega_{ij}\ell(x)y$. With $b=131/1000$, $c=323/20000$, the recovery verifier proves $\ell(x)y\le bx+cy$ by checking its affine endpoints in $y$. For the upper endpoint use $u=\sqrt{1-x}$ and $y=\min(u^2,vu)$, which gives two rational polynomials on either side of $u=v$. Consequently the plane cost is at most $3b(1/3-S)+c\le10185027/89780000$. This is strictly below $341/3000=(2(1-v)-v(37/100))/3$, so every normalized minimum trace up to $37/100$ is covered. This strengthens the small-minimum calculation used in the standalone 7/10 proof.
