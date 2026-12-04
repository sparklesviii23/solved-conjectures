# Stieltjes positivity for the last length-five pattern-packing sequence

The question is from §10 of Blitvić, Kammoun and Steingrímsson, [arXiv:2611.12829v1](https://arxiv.org/html/2611.12829v1#S10). We use their Proposition 10.3 for the enumeration.

**Theorem.** Let $a_{0,0}=1$, put $a_{n,k}=0$ outside $0\le k\le n$, and define
$$
a_{n,k}=a_{n,k-1}+(2n+k+1)a_{n-1,k}\qquad(n\ge1,\ 0\le k\le n).
$$
Then the row sums $\gamma_n=\sum_{k=0}^n a_{n,k}$ are the moments of a probability measure on $[0,\infty)$. In the source's notation these are $N_{13524}^{2}(n+1)=N_{24513}^{2}(n+1)$.

There are two steps. The first constructs a positive law for the diagonal $d_n=a_{n,n}$; this is not yet a representation of $\gamma_n$. The second uses this law to establish complete monotonicity of the Laplace transform for the row sums.

## 1. The diagonal law

Write $Vf(x)=\int_0^x f(u)\,du$ and
$$
J_{n,k}(x)=\frac{a_{n,k}x^{2n+k+1}}{(2n+k+1)!}.
$$
With the same zero conventions, for $n\ge1$ and $0\le k\le n$ the recurrence becomes $J_{n,k}=VJ_{n,k-1}+xVJ_{n-1,k}$, with $J_{0,0}=x$. Group by $h=n-k$ with
$$
f_h=\sum_{n\ge h}z^n J_{n,n-h},\qquad \phi_h=Vf_h\quad(h\ge0),\qquad \phi_{-1}=0 .
$$
Termwise regrouping gives
$$
\phi_h'=x\mathbf{1}_{h=0}+\phi_{h+1}+zx\phi_{h-1}.
$$
Put $z=w^2$ and $\phi_h=w^h x^{h/2}\psi_h$. The gauged system for $x>0$ is
$$
\psi'=w\sqrt{x}\,(S+S^*)\psi-\frac{N}{2x}\psi+x e_0,
$$
where $e_h$ is the standard orthonormal basis for $h\ge0$, $S e_h=e_{h+1}$ and $N e_h=h e_h$.

### 1.1 From the Jacobi matrix to a sphere

Identify $e_h$ with the Chebyshev polynomial $U_h(X/2)$ in $L^2$ of the standard semicircle probability law on $[-2,2]$. These polynomials are an orthonormal basis by $U_h(\cos\theta)=\sin((h+1)\theta)/\sin\theta$. The operator $S+S^*$ becomes multiplication by $X$.

Let $\sigma$ be normalized area measure on the unit sphere $S^3\subset\mathbb R^4$, and write $P_\rho$ for the spherical Poisson kernel at radial factor $0<\rho<1$. This is a rotation-invariant symmetric Markov kernel with stationary law $\sigma$; it acts on homogeneous harmonic polynomials of degree $h$ restricted to the sphere by multiplication by $\rho^h$, by the harmonic extension formula. In particular $P_\rho P_\eta=P_{\rho\eta}$.

The law of $X=2\omega_1$ for $\omega\sim\sigma$ is the standard semicircle law. Also $U_h(\omega_1)$ is a spherical harmonic of degree $h$: its homogeneous extension is the degree-$h$ coefficient of $t$ in
$$
(1-2t x_1+t^2\lVert x\rVert^2)^{-1}.
$$
For real $t\ne0$ small this is a constant multiple of $\lVert x-t^{-1}e_1\rVert^{-2}$, harmonic near the unit ball in dimension four. Consequently, on functions of the first coordinate, $P_{\sqrt{u/v}}$ from $u$ to $v$ realizes the diagonal propagator $(u/v)^{N/2}$.

For $0<u\le1$ let $\omega_u$ have stationary one-time law $\sigma$ and the transitions $P_{\sqrt{u/v}}$ to times $v>u$. Existence of the finite-dimensional laws and their consistency follow from the semigroup identity. The integrals $J_s^*=\int_s^1\sqrt{u}\,\omega_u\,du$ can be taken as $L^2$ limits of Riemann sums. In fact for $u\le v$,
$$
\mathbb E\lVert\sqrt{v}\,\omega_v-\sqrt{u}\,\omega_u\rVert^2=v-u
$$
by the degree-one eigenvalue. This gives convergence uniformly in $s\in[0,1]$ in $L^2$, by integrating step approximations on a common deterministic mesh. All integrals have norm at most $2/3$, and the law is rotation invariant, as are the Riemann sums. These bounds also justify convergence of their moments.

### 1.2 Extracting coefficients

Let $U_w(v,u)$ denote the mild evolution of the gauged linear equation without forcing. It is defined by the absolutely convergent, time-ordered Duhamel series based on $(u/v)^{N/2}$ and the bounded multiplication $w\sqrt{x}\,X$. The norm of its $m$-th term on $0<u\le v\le1$ is at most $(2|w|)^m/m!$, so integration in $u$ and coefficient extraction are justified.

The solution with zero initial data is $\psi(x)=\int_0^x s\,U_w(x,s)e_0\,ds$. To check agreement with the original formal series, every potential insertion changes degree $h$ by one. Thus $[w^m]\psi_h$ vanishes unless $m\ge h$ and $m\equiv h\pmod2$. The recovered $\phi_h=w^h x^{h/2}\psi_h$ therefore has well-defined $z$-coefficients supported in degrees $n\ge h$. These satisfy the stated Volterra equations with zero initial data. Uniqueness follows coefficientwise by increasing $n$, and within each $n$ by decreasing $h$ from $n$ to zero.

In the scalar pairing $\langle e_0,U_w(1,s)e_0\rangle$, factor out the scalar power of $w$ in each Duhamel term and reverse the remaining operator word using self-adjointness of the propagators and multiplication by $X$. The term is then the corresponding stationary, time-ordered moment of the first coordinate, by the Markov property. Thus
$$
\phi_0(1)=\int_0^1 s\,\mathbb E[e^{w I_s}]\,ds,
\qquad I_s=2(J_s^*)_1.
$$
Equivalently, if $S_0$ is independent with density $2s$ on $[0,1]$, the right-hand side is $\tfrac12\mathbb E[e^{w I_{S_0}}]$. It is entire in $w$, since the integral coordinate is bounded.

Let $R=\lVert J_{S_0}^*\rVert$. By rotation invariance, the angle at positive radius is uniform on $S^3$, and the even moments of twice its first coordinate are the Catalan numbers $(2n)!/[n!(n+1)!]$ (integrate against the semicircle density). The zero radius causes no issue. Comparing $[w^{2n}]$ on either side gives
$$
\frac{d_n}{(3n+2)!}
=\frac{\mathbb E[I_{S_0}^{2n}]}{2(2n)!}
=\frac{\mathbb E[R^{2n}]}{2n!(n+1)!}.
$$
By the gamma triplication identity, or by comparing consecutive terms, this is equivalent to
$$
d_n=27^n\frac{(4/3)_n(5/3)_n}{(2)_n}\,\mathbb E[R^{2n}].
$$
Here $(a)_n=a(a+1)\dots(a+n-1)$. Hence the nonnegative random variable
$$
Q=27R^2\, G\,B,
\qquad G\sim\mathrm{Gamma}(5/3,\text{unit scale}),\quad
B\sim\mathrm{Beta}(4/3,2/3),
$$
with all three factors $R,G,B$ independent, has moments $d_n$. In particular $Q\le12G$, so its exponential moment is finite in a neighborhood of zero. For $D(t)=\sum d_n t^n/n!$ one may use $D(t)=\mathbb E e^{tQ}$ for every $t\le0$, which agrees with its power series near zero. In this continuation $D^{(j)}(-x)=\mathbb E[Q^j e^{-xQ}]\ge0$ for $x\ge0$.

## 2. Transfer from diagonal to row sums

Set
$$
P_n(y)=\sum_{k=0}^n a_{n,k}y^{n-k},\qquad
E(t,y)=\sum_{n\ge0}P_n(y)\frac{t^n}{n!},\qquad
G_0(t)=E(t,1)=\sum_{n\ge0}\gamma_n\frac{t^n}{n!}.
$$
These series are analytic near $(t,y)=(0,1)$. To see this, expand the recurrence as weighted north/east paths to $(n,k)$; the weight of the vertical step entering the $i$-th row is at most $3i$, because the predecessor column is at most $i-1$. The horizontal weight is one. The total number of paths to all endpoints $(n,k)$ with $k\le n$ is at most $\sum_{k=0}^n2^{n+k}<2\cdot4^n$. This bounds $\gamma_n\le 2\cdot12^n n!$ and $|P_n(y)|\le\gamma_n\max(1,|y|)^n$.

Put $R_n(h)=a_{n,n-h}$. The original recurrence gives
$$
R_n(j)=\sum_{h\ge j-1}(3n-h)R_{n-1}(h)\qquad(0\le j\le n).
$$
Summing in $j$ with weight $y^j$ gives
$$
(y-1)P_n(y)=y^2(3nP_{n-1}(y)-yP_{n-1}'(y))-d_n
$$
for $n\ge1$. Multiplying by $t^{n-1}/(n-1)!$ and summing yields the PDE
$$
(y-1-3ty^2)E_t+y^3E_y=3y^2E-D'(t).
$$
With $x>0$ small, start the characteristic at $y=1,t=-x$. It is given by
$$
t(y)y^3-(y-1)^2/2=-x.
$$
It reaches $t=0$ at $Y=1+\sqrt{2x}$. Along the characteristic $d(E/y^3)/dy=-D'(t(y))/y^6$. As $E(0,y)=1$, this gives
$$
G_0(-x)=Y^{-3}+\int_1^Y D'(-q_x(y)) y^{-6}\,dy,
\qquad
q_x(y)=\frac{x-(y-1)^2/2}{y^3}\ge0\quad(1\le y\le Y).
$$
Define $F(x)$ on all $x>0$ by this right-hand side, using the diagonal Laplace law from Section 1. We now show every alternating derivative is nonnegative, rather than only the integral for $F$ itself.

Indeed for each $j\ge0$,
$$
(-\partial_x)^j F(x)
=K_j(Y)+\int_1^Y D^{(j+1)}(-q_x(y))y^{-6-3j}\,dy,
\qquad
K_j(Y)=\sum_{k=0}^j a_{j,k}Y^{-2j-3-k}.
$$
When differentiating, the integrand acquires $y^{-3}$ and the next derivative of $D$. The upper endpoint contribution combines with $-\partial_x K_j$: since $Y'=1/(Y-1)$ and $D^{(j+1)}(0)=d_{j+1}=\sum_{k=0}^j(2j+k+3)a_{j,k}$, their sum is
$$
\sum_{k=0}^j (2j+k+3)a_{j,k}
\frac{Y^{-2j-4-k}-Y^{-6-3j}}{Y-1}.
$$
For each $k$ the quotient is the sum of $Y^{-m}$ with $2j+5+k\le m\le6+3j$. The coefficient at $m=2j+5+\ell$, where $0\le\ell\le j+1$, is $\sum_{k=0}^{\min(j,\ell)}(2j+k+3)a_{j,k}=a_{j+1,\ell}$, by the defining recurrence. This proves the claimed formula by induction. Each term is nonnegative.

Bernstein's theorem on completely monotone functions now gives $F(x)=\int_{[0,\infty)}e^{-x u}\,d\mu(u)$ for a positive measure $\mu$. Because $F(x)=G_0(-x)$ near $x=0$, taking $x\downarrow0$ gives $\mu$[0,\infty)$=1$. Applying the same limit to $(-\partial_x)^j F(x)$ by monotone convergence yields $\int u^j\,d\mu(u)=\gamma_j$ for every $j$. This proves the theorem.
