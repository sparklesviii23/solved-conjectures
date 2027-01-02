# A uniform polar estimate for arbitrary weights on six rays

**Theorem.** Suppose $\sum_{i=1}^n a_i [u_i]=I_3$ for unit qutrit columns, $a_i>0$, $n\le6$. There is a triple whose Gram matrix $G$ satisfies
$$
(\operatorname{tr}\sqrt G)^2>1989/250=7.956 .
$$
Thus the matched polar basis of some such triple has sum of squared amplitudes greater than $2.652$, by Cauchy–Schwarz on the diagonal of $\sqrt G$. This suffices for the contact test with costs $A_i=I-[u_i]$ at visibility $.826$. The [sharp balanced estimate](polar-six.md) is slightly stronger for equal weights.

This bound applies to equal-strength isotropic scores. It does not settle the test for general complementary costs in question 3.

## A secant using the real triple product

Suppose every triple has score at most $T=1989/250$. Write $x_{jk}=|u_j^*u_k|^2$, $B_{ijk}=(u_i^*u_j)(u_j^*u_k)(u_k^*u_i)$, $R_{ijk}=\Re B_{ijk}$, $S=x_{ij}+x_{jk}+x_{ki}$ and $D=1-S+2R_{ijk}=\det G$. The [polar identity](polar-six.md) gives
$$
D\le g(S)=\frac{(b+S)^2}{4T},\qquad b=(T-3)^2/4-3 .
$$
We will use
$$
D\le C+\lambda R_{ijk},\qquad
C=200651473/463750000,\qquad \lambda=142/371 .                         \tag{1}
$$
To verify this let $m=1-T/9$, $p=m(1-T)/4$ and let $z_-<0<z_+$ solve $z^2-mz+p=0$. They satisfy $-1/2<z_-<0<z_+<1$ and $0<3z_-^2<3z_+^2<3$. Substitution gives
$$
g(3z_\pm^2)=1-3z_\pm^2+2z_\pm^3=C+\lambda z_\pm^3.
$$
For example the two eigenvalues $1+2z$ and $1-z$ (the latter twice) give $\sqrt{1+2z}+2\sqrt{1-z}=\sqrt T$ at both roots. The second equality follows by reducing the cubic modulo $z^2-mz+p$.

Indeed $(1-\lambda/2)D\le C+\lambda(S-1)/2$ is the secant bound on the convex function $g$ between these two arguments. Smaller $S$ is impossible since $D\ge1-S-2(S/3)^{3/2}$ by the arithmetic-geometric mean inequality. This strictly decreasing lower bound meets the increasing $g$ at $3z_-^2$. For larger $S$ the upper bound $D\le1-S+2(S/3)^{3/2}$ is nonincreasing up to $S=3$ and it meets the secant at $3z_+^2$. This proves (1).

## Pair consequences

Merge any coincident directions, then pad with zero weights to six labels if needed, using duplicates of the remaining rays. The polar hypothesis persists since dependent triples have score at most six. Put
$$
L=1-2C,\quad U=C+\lambda L,\quad
K(a)=1-3L-U(3a-3/2).
$$
For distinct labels $j,k$ multiply (1) by $a_l$ and sum on $l\notin\{j,k\}$. The determinant sum is $1-x_{jk}$ by projecting onto the perpendicular line, also valid for parallel rays. The sum of real triple products is $(1-a_j-a_k)x_{jk}$ by the resolution. Rearrangement gives
$$
x_{jk}\ge\frac{1-C(3-a_j-a_k)}{1+\lambda(1-a_j-a_k)}
\ge L+U(a_j+a_k-1).                                        \tag{2}
$$
The second bound is the tangent at $a_j+a_k=1$ of a convex function of that sum, whose denominator stays positive on $[0,2]$.

Keep the nonnegative slack
$$
r_{ijk}=C+\lambda R_{ijk}-D_{ijk}.
$$
Indeed, the first inequality in (2) loses exactly $\sum_{l\ne j,k} a_l r_{jkl}/(1+\lambda(1-a_j-a_k))$.

## Counting triples away from the lightest label

Fix a heaviest label $i$ and a different lightest label $o$. Set $h=a_i$, $\ell=a_o$, $c=1-h$, $z=(3-h-\ell)/4$. Write $e_k$ for the elementary symmetric polynomial of degree $k$. The five weights $b$ excluding $o$ satisfy
$$
\begin{aligned}
0&\le\sum_{\{j,k,l\}\not\ni o}a_ja_ka_l r_{jkl}\\
&= C e_3(b)-1+\ell+
\frac{\lambda}{6}\left(3-3\sum a_j^2+2\sum a_j^3
-3\ell\left((1-\ell)^2-\sum_{j\ne o}a_j^2 x_{oj}\right)\right).
\end{aligned}
$$
In the last line the unrestricted sums include all six labels. The determinant terms sum to $1-\ell$ by Cauchy–Binet at $I-\ell[u_o]$. For the product terms, expand the trace of the cube of the resolution and remove repeated slots, using $\sum_k a_k x_{jk}=1$. Finally, the triples incident to $o$ use the identity
$$
2\sum_{j<k,\ j,k\ne o} a_j a_k R_{ojk}
=(1-\ell)^2-\sum_{j\ne o}a_j^2 x_{oj}.
$$
This follows by taking the squared norm of $\sum_{j\ne o}a_j[u_j]u_o=(1-\ell)u_o$.

Replace $\sum_{j\ne o}a_j^2 x_{oj}$ by its upper bound $h(1-\ell)$. For the remaining terms, replacing the four weights other than $h,\ell$ by their mean $z$ increases the bound. Indeed averaging two of these four, say $p,q$ with sum $s$, adds
$$
\tfrac14(p-q)^2\left(C(3-\ell-s)+\lambda(1-s)\right)\ge0 .
$$
Here $h\ge s/2$ and the remaining two are at least $\ell$, so $s\le2(1-\ell)$. Thus $3-\ell-s\ge1$ and $C>\lambda$. This proves the claimed maximization, e.g. by taking a maximizer on the compact set of four weights in $[\ell,h]$ of fixed sum. We have proved
$$
0\le J=C(4z^3+6hz^2)-1+\ell
+\frac{\lambda}{6}\left(3-3(\ell^2+h^2+4z^2)
+2(\ell^3+h^3+4z^3)-3\ell(1-\ell)(1-\ell-h)\right).            \tag{3}
$$

Now exclude the heaviest label instead, calling the five weights $a'$ and the five slots ordinary. On these slots define the quadratic forms
$$
\mathcal Q(v)=\sum_{j<k} v_j v_k (C+\lambda R_{ijk}),
\qquad \mathcal R(v)=\sum_{j<k} v_j v_k r_{ijk}.
$$
Projection off the anchor $u_i$ gives a planar resolution, so Cauchy–Binet and the same squared-norm calculation give
$$
0\le\mathcal R(a')=\mathcal Q(a')-1=
C e_2(a')-1+\frac{\lambda}{2}\left(c^2-\sum_{j\ne i}a_j^2 x_{ij}\right).
$$
We have $e_2(a')\le6z^2+4z\ell$ and
$$
\sum_{j\ne i}a_j^2 x_{ij}\ge \ell c+4z(z-\ell)(L+U(h+z-1)).
$$
The latter follows by writing $a_j^2=\ell a_j+a_j(a_j-\ell)$ and applying Jensen at $z$ to the convex function $a(a-\ell)\max(0,L+U(h+a-1))$ on $a\ge\ell$. It is a product of nonnegative nondecreasing convex functions. Therefore
$$
\mathcal R(a')\le E=C(6z^2+4z\ell)-1+
\frac{\lambda}{2}\left(c(c-\ell)-4z(z-\ell)(L+U(h+z-1))\right).          \tag{4}
$$

## The scalar comparison

For $0\le\ell\le1/2\le h\le1$ with $5\ell+h\le3\le\ell+5h$, the condition $J\ge0$ implies $\ell\ge3/8$. Thus all weights are positive and no coincidences or padding were needed. Put
$$
y=\max(\ell,3-4h-\ell),\qquad
F(a)=C+\lambda(1-\ell/a)(L+U(a+h-1))
-\frac{\lambda(1-\ell)}{2a}K(a).
$$
Here $y$ bounds the second smallest weight from below. Under the same conditions,
$$
F(\ell)>0,\qquad
(1-3\lambda/8)E<\ell y \sqrt{F(\ell)F(y)}.                  \tag{5}
$$
These scalar assertions are verified by running `python3 -IS check_polar.py` in this directory. The checker bisects rational rectangles in $(\ell,h)$, verifying 2,508 leaves at depth at most 20. It bounds $J,E$ above by ordinary interval endpoints, also using convexity of $c(c-\ell)$ in $c$ and monotonicity of $\ell(1-\ell)$. Once $\ell\ge3/8$ the factor $L+U(h+z-1)$ is positive.

For clarity, the lower bounds for the right side of (5) use the following monotonicities. First $F(\ell)$ increases in $\ell$, since $K(\ell)/\ell$ is positive decreasing up to $1/2$. For $a\ge\ell$, the expression $F(a)$ is nondecreasing in $h$. After replacing $h$ by its lower endpoint, $F(a)$ is still increasing in $a\ge3/8$, even below $\ell$. Indeed its derivative divided by $\lambda$ is
$$
U+\frac{\ell(L+U(h-1))+(1-\ell)(1-3L+3U/2)/2}{a^2}>0
$$
since $L-U/2>-1/8$ and $1-3L+3U/2>1$. Thus for $F(y)$ one can lower $h$, then lower $y$, then take the lesser endpoint in $\ell$ by affinity. The checker compares squares with $\max(0,E)$.

## A fluctuation in the projected resolution

Choose nonzero real $d$ on the ordinary slots, extended by $d_i=0$, with $\sum d_j=0$ and the compression of $Y=\sum d_j[u_j]$ to $u_i^\perp$ equal to $\mu I_2$. These impose at most four real homogeneous equations on five unknowns. Scale $d$ so the maximum and minimum of $d_j/a_j$ have product $-1$. Thus $-d_jd_k\le a_j a_k$, and
$$
-\mathcal R(d)\le\mathcal R(a').
$$
Since $\operatorname{tr}Y=0$, its flag entry is $-2\mu$. Using $X=(x_{jk})$ including the unit diagonal gives
$$
\|Yu_i\|^2=\tfrac12\operatorname{tr}Y^2+\mu^2
=\tfrac12 d^\top Xd+\mu^2.
$$
Another bound is $\|Yu_i\|^2\le\sum_j d_j^2 x_{ij}/a_j$ since the matrix with columns $\sqrt{a_j}u_j$ is a coisometry.

Write $\Theta=1+\lambda(1-2\ell)$. We claim
$$
d^\top Xd\le\sum_j\frac{K(a_j)}{a_j}d_j^2+
\frac{6h}{\Theta}\mathcal R(d).                               \tag{6}
$$
Indeed, using $\sum_k a_k x_{jk}=1$,
$$
\sum_j d_j^2/a_j-d^\top Xd
=\sum_{j<k}a_ja_k x_{jk}(d_j/a_j-d_k/a_k)^2.
$$
Insert the tangent in (2). Its contribution is
$$
\sum_j \frac{d_j^2}{a_j}
\left(3L+U(3a_j+\sum_k a_k^2-3)\right)
\ge\sum_j(1-K(a_j)) d_j^2/a_j
$$
by $\sum d_j=0$ and $\sum a_k^2\ge3/2$. The remaining nonnegative excess in each $x_{jk}$ is at least $\sum_{l\ne j,k}a_l r_{jkl}/\Theta$. Keep only terms from triples containing $i$. For each ordinary pair $j,k$, the three edges of this triple contribute at least
$$
\frac{h r_{ijk}}{\Theta}\left(
a_ja_k(d_j/a_j-d_k/a_k)^2+
\frac{a_k}{a_j}d_j^2+\frac{a_j}{a_k}d_k^2\right)
\ge-\frac{6h r_{ijk}}{\Theta}d_jd_k .
$$
This proves (6).

The determinant of the planar compression of $Y$ gives $\mathcal Q(d)-\mathcal R(d)=\mu^2$ by Cauchy–Binet with signed weights. Combining the coisometry bound with weight $\ell$ and the trace formula with weight $1-\ell$, then using (6) and (2), yields
$$
\begin{aligned}
2\mathcal R(d)+2\mu^2
&=-C\|d\|^2+\lambda\left(\|Yu_i\|^2-\sum_j d_j^2 x_{ij}\right)\\
&\le\lambda(1-\ell)\mu^2-\sum_j F(a_j)d_j^2+
\frac{3\lambda(1-\ell)h}{\Theta}\mathcal R(d).
\end{aligned}
$$
The coefficient $A=1-3\lambda(1-\ell)h/(2\Theta)$ satisfies $0<A\le1-3\lambda/8$, since $h\ge1/2$ and $(1-\ell)/\Theta\ge1/2$. Therefore
$$
2(1-3\lambda/8)E\ge-2 A\mathcal R(d)\ge\sum_j F(a_j)d_j^2.
$$
Take the two indices attaining the extreme ratios $d_j/a_j,d_k/a_k$. They satisfy $-d_jd_k=a_j a_k$. Since $F$ increases on $a\ge\ell$, their terms alone are at least $2\ell y\sqrt{F(\ell)F(y)}$ by the arithmetic-geometric mean inequality. This contradicts (5), proving the theorem.
