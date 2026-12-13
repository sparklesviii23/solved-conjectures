# A variable-mass lemma and its limitation

**Scope.** This is a planar vector lemma. The proposed application to the qutrit path at 0.7984 fails because the last diagonal of a pair of basis columns depends on label counts. The lemma controls mass, which need not give those counts. The valid 0.796 theorem uses equal masses.

## A planar lemma

Identify complex numbers with two-dimensional real vectors. Put $r=59/1000$, $\lambda=89394/100000$ and $P=\sqrt{1-r^2}$. Let $p_i$ be a distribution on unit directions $z_i$ of mean zero.

A trial chooses two labels $i,j$, a number $t\in[0,1]$ and two unit directions $u,v$ with $|tu+(1-t)v|=r$. It assigns mass and vector $(t,tu)$ to $i$ and $(1-t,(1-t)v)$ to $j$. Repeated labels are allowed. There is a mixture of trials with total expected data $(p_i,\lambda p_i z_i)$ at every label.

### Separation and disks

The set of trial data is compact and its convex hull has total mass one. By separation it suffices to prove
$$
 \sum_i p_i s_i\ge\lambda\sum_i p_i X_i\cdot z_i
$$
whenever the left-minus-right functional on mass and vector data with coefficients $s_i,-X_i$ is nonnegative on every trial. Repeating a label gives $s_i\ge r|X_i|$. Strictly increase all $s_i$ by an arbitrarily small amount. It suffices to prove the assertion with these positive, strict dual prices.

For any unit direction $e$ and orthogonal unit vector $e^\perp$, put
$$
 Y=h e+P k e^\perp,\qquad h^2+k^2=1,\qquad
 t=(1+r h)/2,\quad tu=(re+Y)/2,\quad (1-t)v=(re-Y)/2 .
$$
Both directions are unit by direct calculation. Optimizing over $(h,k)$ gives
$$
 s_i+s_j-r e\cdot(X_i+X_j)>
 \sqrt{(e\cdot(X_i-X_j)-r(s_i-s_j))^2+P^2(e^\perp\cdot(X_i-X_j))^2}.
$$
Square this strict inequality and rearrange to obtain
$$
 4(s_i-r e\cdot X_i)(s_j-r e\cdot X_j)>
 P^2\big(|X_i-X_j|^2-(s_i-s_j)^2\big).                 \tag{1}
$$

It is sufficient to find $T$ with $\lambda|X_i-T|\le s_i$ for every $i$, because the directions have mean zero. Suppose there is no such $T$. Choose $T$ minimizing $\max_i |X_i-T|/s_i$, which is attained by coercivity. On the active indices write $R_i=|X_i-T|$ and $N_i=(X_i-T)/R_i$. Their convex hull contains the origin. Otherwise a small move toward a common strict positive direction for the $N_i$ decreases the maximum. Keep a minimal balanced subset of at most three such directions by planar convexity. Increase the prices of these labels to $\lambda R_i$ and restrict to their trials. Strict positivity of the functional is preserved, so (1) holds for the new prices.

Apply (1) with $e$ in the direction of $X_i/R_i+X_j/R_j$ or arbitrary if the sum vanishes. Use the arithmetic-geometric mean inequality on its two positive factors divided by $R_i$ and $R_j$. Write $l_i=1/R_i$ and $d_{ij}=|N_i-N_j|/2$. This gives
$$
 r\left|\frac{N_i+N_j}{2}+\frac{l_i+l_j}{2}T\right|
 + P\sqrt{d_{ij}^2+(1-\lambda^2)\frac{(l_i-l_j)^2}{4l_i l_j}}
 <\lambda .                                                \tag{2}
$$

Two antipodal directions would have $d_{ij}=1$ with $P>\lambda$. Thus there are three directions around the origin with successive gaps strictly less than $\pi$.

### Finite exclusion

Let $2h_i$ be the gap between the other two directions away from $N_i$. We have $\sum h_i=\pi$ and $0<h_i<\pi/2$. Sort $a_i=\cos h_i$ in increasing order and use indices $0,1,2$. By (2), $a_i>2/5$ since $21P^2/25>\lambda^2$. Also $a_0\le1/2$ and
$$
 a_2=\sqrt{(1-a_0^2)(1-a_1^2)}-a_0a_1< 1-2(2/5)^2=17/25 .
$$
In particular $\sin^2 h_i>21/40$. No ratio of $l$'s can be 8 or greater, since
$$
 P^2\big(21/40+(1-\lambda^2)49/32\big)>\lambda^2.
$$
Scale all $l_i$ by a common factor, with inverse scaling of $T$, to set $l_0=1$.

For $\{i,j,k\}=\{0,1,2\}$ let $m_i=(l_j+l_k)/2$ and $b_i=(N_j+N_k)/(2a_i)$. The three inequalities (2) put $-T$ strictly inside disks centered at $a_i b_i/m_i$ of radii
$$
 t_i=\frac{\lambda-P\sqrt{1-a_i^2+(1-\lambda^2)(l_j-l_k)^2/(4l_j l_k)}}{r m_i}.
$$
The dot product $b_j\cdot b_k=-a_i$ follows from the gaps. Hence a lower bound $c_i$ on $a_i/m_i$ gives a lower bound $D_{jk}=c_j^2+c_k^2+2c_jc_k\underline a_i$ on the squared center distance, using lower endpoints $\underline a_i$.

[cover.py](cover.py) covers $(a_0,a_1,l_1,l_2)$ in $[2/5,1/2]\times[2/5,7/10]\times[1/8,8]^2$ by bisection. The scale $S=2^{32}$ is used for integer endpoints. Initial bounds round outward. The interval for $a_2$ uses the monotone formula above and integer square roots rounded out. Sorting tightens the intervals. The lower bound on $(l_j-l_k)^2/(4 l_j l_k)$ is zero if the intervals overlap, and otherwise uses the two nearest endpoints by monotonicity in the ratio. Integer floors give lower bounds on $P$, $1-\lambda^2$, the radical, the center lengths and the squared distances. Upper radii use ceiling division. In the code center lengths and radii have scale $S$ and squared distances have scale $S^2$. The inputs $r,\lambda$ are in millionths.

Each leaf violates the ordering, has a nonpositive upper radius, or passes one of two distance tests. For upper radii $u_i>0$, any strict intersection implies that the matrix
$$
 M_{jj}=2u_j^2,\qquad M_{jk}=u_j^2+u_k^2-D_{jk}\quad(j\ne k)
$$
has $y^T M y>0$ for every nonzero $y\ge0$. This follows by the weighted variance identity applied to the centers about the point of intersection. The first test excludes a pair with $D_{jk}\ge(u_j+u_k)^2$.

For the other test, divide $M_{jk}$ by $2u_j u_k$ including the diagonal. Denote the three off-diagonals of the resulting unit-diagonal matrix by $a,b,c$. They exceed $-1$ after the pair test. If $1+a+b+c\le0$, all pair sums are negative and each entry is strictly below 1. If also $1+2abc\le a^2+b^2+c^2$, the determinant is nonpositive. Place $c$ in the first two coordinates. Set the third variable to one and minimize in the first two. Their values $(-b+ca)/(1-c^2)$ and $(-a+cb)/(1-c^2)$ are positive. For example $b<\min(-a,-c)$ implies $b<ca$ since $|a|,|c|<1$ and $a+c<0$. The minimized value is the determinant divided by $1-c^2$. This contradicts strict positivity on the nonnegative orthant. The code clears all denominators.

The verified cover excludes (2), which proves the disk assertion and hence the planar lemma. A second run uses $S=2^{40}$.

### Two endpoint versions

For $r=0$, take $\lambda=\sqrt3/2$. Equal masses with opposite directions imply $s_i+s_j\ge |X_i-X_j|$. In the strictly enlarged active set above some pair has angle at least $2\pi/3$. Its distance is at least $\sqrt3(R_i+R_j)/2$ by the cosine rule, contradicting strict feasibility. For $r=1$, take $\lambda=1$ and repeat the sampled label with its own direction.

Replay with `python3 -IS cover.py 32 59000 893940` and `python3 -IS cover.py 40 59000 893940`. See [c59.log](c59.log) and [c40.log](c40.log).
