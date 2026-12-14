# A sharp plane bound and a near-singular qutrit comparison

**Analytic results.** Let $W_i\succeq0$ be a nonempty finite family of qutrit scores. Let $Y$ minimize $\operatorname{tr}Y$ subject to $Y\succeq W_i$ for all $i$, and write its eigenvalues as $x\ge y\ge z\ge0$. The ordinary POVM optimum is $T=x+y+z$. Write $B$ for the maximum total score on a single orthonormal basis with arbitrary labels, allowing repeats. Put
$$
 \rho=\sqrt{8/9},\qquad \delta=1-\rho .
$$

1. For **arbitrary positive scores** with $T>0$,
$$
 B\ge\frac{(x+y)^2-2\delta xy}{x+y+z}. \tag{1}
$$
In particular, when $Y$ has rank at most two, $B/T\ge(1+\rho)/2=0.97140452\ldots$. The tetrahedron on a plane attains this ratio.
2. Suppose the $W_i$ have **rank at most one**, with arbitrary strengths. Write $r=z/y$ when $y>0$. If $r\le217/2500=0.0868$, the basis optimum is at least the maximum POVM score after depolarization at
$$
 v(r)=\min\left\{9/10,\ 1-\frac{r^2+4r+2\delta}{(1+r)(2+r)}\right\}
 \ \ge\ 0.79315266\ldots>v_H. \tag{2}
$$
If $y=0$, a constant label suffices at visibility one.

The comparison in part 2 is unchanged by a common additive Hermitian shift of the scores. In that case compute $Y$ for the positive rank-one representatives. The hypothesis on $Y$ concerns the **unnoised** problem. This extends coverage in a different spectral region from the [near-scalar theorem](../qutrit-adjugate-prices/Result.md). It leaves intermediate spectra and general N22 open.

## A tetrahedron and a tilted height

Let $n_i$ be unit vectors in real three-space, and suppose there are probabilities $p_i$ with $\sum p_i n_i=0$. Given real numbers $g_i$ with $\sum p_i g_i\le1/2$, and any linear functional $a$ and number $b\ge0$, there are probabilities $q_i$ supported on at most three indices such that, writing $m=\sum q_i n_i$,
$$
 \sqrt{1-|m|^2}+a(m)-b\sum_i q_i g_i\ \ge\ \rho-b/2 . \tag{3}
$$

To see this first minimize the mean of $g_i$ among zero-mean distributions and use a vertex. There are at most four affinely independent points in its support. Three or fewer suffice immediately. Otherwise their tetrahedron contains the origin in its interior, and the interpolant of the four $g_i$ there is $g_0+u\cdot m$, $g_0\le1/2$. It suffices to find a boundary point with
$$
 \sqrt{1-|m|^2}+w\cdot m\ge\rho,\qquad w\cdot m=a(m)-b\,u\cdot m.
$$
This superlevel set is convex in the closed unit ball and contains zero. If $|w|\ge\rho$, take the segment from zero to $w/|w|$. It meets the tetrahedron boundary inside the set.

For $|w|<\rho$, squaring is equivalent, giving the ellipsoid
$$
 m^{\mathsf T}(I+ww^{\mathsf T})m-2\rho w\cdot m\le 1-\rho^2.
$$
It is contained in the unit ball by the same inequality. Its center is $c=\rho w/(1+|w|^2)$ and its shortest radius is
$$
 \frac{\sqrt{1+|w|^2-\rho^2}}{1+|w|^2}\ge\frac13 ,
$$
since $t(7-t)\ge0$ at $t=|w|^2\le8/9$. If the center is outside the tetrahedron the segment from zero works. Otherwise a face is at distance at most $1/3$ from it. Indeed for any interior center $c$ with barycentric coordinates $p'_i$, let $d_i$ be its distance to face $i$ and $h_i$ the altitude of vertex $i$. Then $d_i=p'_i h_i$ and $h_i\le |n_i-c|+d_i$. Thus
$$
 3\min_i d_i\le\sum_i(1-p'_i)d_i
 \le\sum_i p'_i |n_i-c|\le\sqrt{1-|c|^2}\le1.
$$
The ball of radius $1/3$ in the ellipsoid reaches the boundary. This proves (3).

## From a projected optimal measurement to a basis

Assume $y>0$. By SDP duality and complementary slackness refine an optimal POVM into $u_i u_i^*$ with masses $s_i>0$, where the $u_i$ are unit vectors, $\sum s_i u_i u_i^*=I$ and $W_i u_i=Y u_i$. Duplicate labels as needed. For $u_i^*Y u_i>0$, positive semidefiniteness and Cauchy give
$$
 W_i\succeq\frac{Y u_i u_i^*Y}{u_i^*Y u_i}.
$$
Work in the eigenbasis of $Y$. Let $Q$ project onto the first two axes. Drop terms with $t_i=\|Q u_i\|^2=0$ and put
$$
 h_i=Q u_i/\sqrt{t_i},\quad
 g_i=|(u_i)_3|^2/t_i,\quad p_i=s_i t_i/2.
$$
Then $\sum p_i h_i h_i^*=I_2/2$ and $\sum p_i g_i\le1/2$. In Bloch coordinates $h_i h_i^*=(I_2+n_i\cdot\sigma)/2$, so $\sum p_i n_i=0$.

For arbitrary probabilities $q$ on at most three of these slots put $H=\sum q_i h_i h_i^*$, $L=\operatorname{tr}(\operatorname{diag}(x,y)H)$ and $G=\sum q_i g_i$. Form the three columns $\sqrt{q_i/t_i}\,Y u_i$, padding by zeros. A unitary polar factor maximizes their real trace pairing with the basis and attains their nuclear norm. By Cauchy with denominators $q_i(u_i^*Y u_i)/t_i$ on the positive slots, the basis score is at least the squared nuclear norm divided by $L+zG$. Padding columns may be assigned any labels of nonnegative scores. Projecting the columns by $Q$ can only decrease this norm. For the two nonzero singular values, allowing zeros, the squared sum after projection is
$$
 \operatorname{tr}(\operatorname{diag}(x^2,y^2)H)+2xy\sqrt{\det H}
 =(x+y)L-xy(1-\sqrt{1-|m|^2}),
$$
where $m=\sum q_i n_i$ and $L=(x+y+(x-y)m_3)/2$.

Let $B_0$ be the right side of (1). To get $B\ge B_0$ it suffices to have
$$
 \sqrt{1-|m|^2}+\frac{(x+y-B_0)(x-y)}{2xy}m_3-\frac{B_0 z}{xy}G
 \ge 1-\frac{(x+y-B_0)(x+y)}{2xy}.
$$
The right side equals $\rho-B_0z/(2xy)$. This is precisely (3). For $y=0$, all scores are multiples of one common rank-one projector and the largest multiple attains $T$.

## Sharpness at rank two

Take the four unit projectors on a qubit tetrahedron in a fixed plane as scores, extended by zero. Their upper bound is the plane projector and the half-projectors are optimal qubit effects, completed by the perpendicular line on any label. Thus $T=2$.

For any choice of three labels, the square root of the basis score is the Euclidean norm of the three complex assigned overlaps. Maximizing over a unit vector of coefficients and then over bases gives the nuclear norm of the three weighted columns, maximized over coefficients. Column phases do not change this norm. If $q$ are the squared coefficient moduli, its square equals $1+\sqrt{1-|m|^2}$. With at most three distinct labels, merge repeats. Tetrahedral inner products $-1/3$ give $|m|^2=(4\sum q_i^2-1)/3\ge1/9$. Equal weights on a face attain equality. This proves sharpness.

## A noisy upper bound for rank-one scores

Set $\alpha=(1-v)/3$, $q=v+\alpha$. For a unit probe $P$ let $D(P)=vP+\alpha I$. Since $0\preceq W_i\preceq Y$ and $\operatorname{rank}W_i\le1$,
$$
 \operatorname{tr}(W_i D(P))\le\lambda_{\max}(D(P)^{1/2}Y D(P)^{1/2}).
$$
Refine any noisy-input optimization into probes of total mass three resolving $I$. The bound on their sum is subadditive in $Y$. Split $Y=zI+\operatorname{diag}(X,U,0)$, $X=x-z$, $U=y-z$. The scalar part contributes $3qz$.

For the other term let the probe have squared projection $t$ onto the first two axes and normalized plane projection $h$. The top eigenvalue equals that of
$$
 \alpha\operatorname{diag}(X,U)+vt\operatorname{diag}(\sqrt X,\sqrt U)hh^*
                    \operatorname{diag}(\sqrt X,\sqrt U).
$$
By convexity in $t$, bound it by the endpoint chord. The total weight of $t=0$ is one, contributing $\alpha X$. The total weight of $t=1$ is two and the plane probes have mean $I_2/2$. At this endpoint the determinant is the constant $\alpha q XU$. The top eigenvalue as a function of the trace $t'$ is $(t'+\sqrt{t'^2-4\alpha q XU})/2$, concave on the allowed interval. Jensen bounds the plane total by $h_0+\sqrt{h_0^2-4\alpha q XU}$ for $h_0=(1-\alpha)(X+U)/2$. Thus the deficit of the noisy optimum from $T$ is at least
$$
 6\alpha z+\alpha U+h_0-\sqrt{h_0^2-4\alpha q XU}.
$$

## Comparing the two bounds

Normalize $y=1$, $x=t\ge1$, $z=r\le217/2500$ and take $v=v(r)$. For $X=t-r$, $U=1-r$, rationalization gives
$$
 h_0-2\alpha U-\sqrt{h_0^2-4\alpha q XU}
 =\frac{2\alpha v U(X-U)}{h_0-2\alpha U+\sqrt{h_0^2-4\alpha q XU}}
 \ge\frac{2\alpha v(1-r)}{1-\alpha}\,\frac{t-1}{t+1}.
$$
The denominator is positive and at most $2h_0\le (1-\alpha)(t+1)$. The noisy deficit is therefore at least
$$
 (1-v)(1+r)+\frac{2\alpha v(1-r)}{1-\alpha}\,\frac{t-1}{t+1}.
$$
The deficit allowed by (1) is
$$
 L(t,r)=r+\frac{(t+1)r+2\delta t}{t+1+r}.
$$
At $t=1$, (2) ensures $(1-v)(1+r)\ge L(1,r)$. Subtracting $L(1,r)$ gives
$$
 L(t,r)-L(1,r)
 =\frac{(t-1)(r^2+2\delta(1+r))}{(2+r)(t+1+r)}.
$$
It suffices that
$$
 \frac{2\alpha v(1-r)}{1-\alpha}>\frac{r^2+2\delta(1+r)}{2+r}.
$$
The right side increases in $r$. The left decreases with $r$ at fixed $v$ and with $v$ at fixed $r$ on $[3/4,9/10]$. The uncapped expression in (2) decreases in $r$ since the derivative of the subtracted fraction has numerator $8-6\delta+(4-4\delta)r-r^2>0$. On $[0,.03],[.03,.04],[.04,.0868]$ the caps $.9,.888,.87$ respectively prove the last strict inequality by substitution at the upper endpoints in $r$. This proves (2). The check of $v_H$ uses its defining cubic $72v^3-36v^2-18v+1$, increasing above $3/4$.

## Reproduction

[The rational check](proof.log) uses the standard library. The geometric proof is analytic. [The floating regression](geometry.log) uses NumPy and SciPy on 1,100 random examples and the tetrahedron. It explicitly builds the projected tetrahedron, chooses a face and rounds the columns by a unitary. [The initial omission rule](tail.log) and [the tilted-height bounds](sphere.log) are numerical threshold diagnostics only.

~~~sh
python3 -IS verify.py
python geometry.py
python tail.py
python sphere.py
~~~
