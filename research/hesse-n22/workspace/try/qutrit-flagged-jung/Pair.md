# A certified inequality for one pair

This is the interval lemma used in [Result.md](Result.md). It uses the same $p,q,V,s_0,d_0,\kappa,\rho,s_-,s_+$.

## Coordinates

Swap $i,j$ if needed so $r_j\ge r_i$. Define
$$
 e=\frac{r_j-r_i}{r_j+r_i},\qquad z=\frac{|T|}{2}\left(\frac1{r_i}+\frac1{r_j}\right).
$$
Then $x_i=z(1+e)$ and $x_j=z(1-e)$. The distance and repeated-label inequalities give
$$
 s\in[s_-,s_+],\quad 0\le e\le\sqrt{1-s_-^2/s_+^2},
 \qquad 0<z\le 1+V/q.
$$
Indeed $s^2(1-e^2)>s_-^2$ and $|T|\le |X_i|+r_i$.

Use the unit sum and unit difference of $N_i,N_j$ as orthogonal axes. Write $a,b$ for the components of $\ell$ on these axes, $r^2=a^2+b^2\le1$, $c=2s^2-1$ and $d=\sqrt{1-s^2}$. Then
$$
 u_i=sa+db,\quad u_j=sa-db,\quad D_{ij}=4s^2d^2(1-r^2).
$$
With $A=p^2+q^2-V^2$ define
$$
 m=sd+z(da+seb),\quad W=(1-r^2)(d^2+s^2e^2),\quad P=m^2+z^2W.
$$
The strict loss implies $\delta<0$ where
$$
\begin{aligned}
 \delta&=\frac{f_{ij}^2-V^2(r_i+r_j)^2}{4r_i r_j}\\
 &=p^2d^2+q^2s^2-V^2+\frac{Ae^2}{1-e^2}
   +q^2[2z(sa-edb)+z^2(1-e^2)]+2pq\sqrt{P}.
\end{aligned}
$$
In the cross product, the two rescaled vectors are the sum and difference of $s e_++z\ell$ and $d e_-+ze\ell$, with $e_\pm$ the chosen real axes. Their parallelogram area is $2\sqrt P$.

## Coefficients and claim

Set $c_0=-1/3$ and
$$
 K_0=\tfrac12(p^2-q^2)-pq(1/3-c_0)/(4s_0d_0),\qquad
 \beta=\frac{2q(qs_0+pd_0)}{K_0 s_0(1-c_0)}.
$$
For $(x,y)=(x_i,u_i)$ put $L=2/5$, $J_x=(1+Lx^2)^2$ and take the following polynomials, with every displayed decimal exact.
$$
\begin{aligned}
 f={}&0.847724 y+x(-0.138167+0.784404 y^2)\\
    &+x^2 y(0.035713+0.141227 y^2)\\
    &+x^3(-0.067411+0.461078 y^2-0.641705 y^4),\\
 b_*={}&-0.116459 y+x(-0.323575-0.184995 y^2)\\
    &+x^2 y(0.031128-0.163443 y^2),\\
 g_*={}&0.061981+0.029644 x(1-y)+0.054742 x^2(1-y)^2.
\end{aligned}
$$
The functions used in the ordered pair inequality are
$$
 F_i=3/4+xf/J_x,\quad B_i=x(-\beta+x b_*)/J_x,\quad
 G_i=x^2g_*/J_x,\quad H_i=0.167817 x^2/J_x.
$$
In particular $G_i,H_i\ge0$. Use the same functions on $j$. For any real $F$, the minimum $h(F)$ from [Result.md](Result.md) is $\kappa F+1/(12\kappa)$ below $1/(12\kappa^2)$ and $\sqrt{F/3}$ above it. This increasing function is continuously differentiable with nonincreasing derivative. The two formulas and derivatives agree at the join.

**Claim.** If $\delta<0$ on this domain, then $\Phi=(\phi_{ij}+\phi_{ji})/2>0$. The ordered expression is
$$
\begin{aligned}
 \phi_{ij}={}&F_i c+h(F_i)+(c-2/3)/4+B_i(u_j-cu_i)\\
 &+G_i[\rho(1-c)(1-u_i^2)-D_{ij}]\\
 &+H_i[u_j^2-cu_i^2-\kappa(1-c)].
\end{aligned}
$$

## Removal of the equality at zero shift

Near $z=e=0$ the two tests vanish to first order in the same limiting direction. A third test removes this loss of precision. The following identities justify the function named smooth in [pair.hpp](pair.hpp).

Put $E_i=1+e$, $E_j=1-e$, and write
$$
 F_i=3/4+z\widehat f_i,\qquad
 B_i=-\beta x_i+z^2\widehat b_i,\qquad
 G_i=z^2\widehat g_i,\qquad H_i=z^2\widehat h_i.
$$
Use the continuous formulas $\widehat f_i=E_i f/J_x$, $\widehat b_i=E_i^2[b_*+\beta Lx(2+Lx^2)]/J_x$, $\widehat g_i=E_i^2 g_*/J_x$, $\widehat h_i=0.167817 E_i^2/J_x$.

For $F_i>0$, use
$$
 h(F_i)\ge\sqrt{F_i/3}=
 \tfrac12+z\widehat f_i/3-
 \frac{z^2\widehat f_i^2}{9(\sqrt{F_i/3}+1/2)^2}.
$$
Let $R_i$ be the sum of the three bracket terms in $\phi_{ij}$ with $B_i,G_i,H_i$ replaced by $\widehat b_i,\widehat g_i,\widehat h_i$, minus $\widehat f_i^2/[9(\sqrt{F_i/3}+1/2)^2]$. Overbars denote arithmetic means of the two orientations. Then
$$
 \Phi\ge(1+z\overline{\widehat f})(c-c_0)
       -\beta z[s(1-c)a-ed(1+c)b]+z^2\overline R.
$$
For $S=sd+s_0d_0$ set
$$
 K=\tfrac12(p^2-q^2)-\frac{pq(1/3-c)}{2S},
 \qquad U=2q(qs+pd),\qquad V_1=2q(ps-qd).
$$
The identity $(sd)^2-(s_0d_0)^2=(1/3-c)(c-c_0)/4$ gives
$$
 \delta=-K(c-c_0)+Uza+V_1zeb+\frac{Ae^2}{1-e^2}
       +z^2\left[q^2(1-e^2)+\frac{2pqW}{\sqrt P+m}\right]
$$
when the last denominator is positive. The divided difference of $K$ at $c_0$ is
$$
 K_1=\frac{pq}{2S}\left[1+\frac{(1/3-c_0)(1/3-c)}{8s_0d_0S}\right].
$$
Hence $U-K\beta s(1-c)=(c-c_0)J$ with
$$
 J=q\left(\frac q{s+s_0}-\frac p{d+d_0}\right)-
 \beta\left[K\left(\frac{1-c}{2(s+s_0)}-s_0\right)+K_1s_0(1-c_0)\right].
$$
Set $O=\overline{\widehat f}+Ja/K$, $\lambda=1+zO$ and let $h_*=\max(z,e)>0$, $Z=z/h_*$, $E=e/h_*$. The following lower bound results by cancellation.
$$
\begin{aligned}
 \frac{K\Phi+\lambda\delta}{h_*^2}
 \ \ge\ &Z^2\left[K\overline R+\lambda\left(q^2(1-e^2)+\frac{2pqW}{\sqrt P+m}\right)+OUa\right]\\
 &+(\lambda V_1+K\beta d(1+c))ZEb+\frac{\lambda A E^2}{1-e^2}.
\end{aligned}
$$
The checker uses this right side only with $F_i,F_j,K,\sqrt P+m$ positive and $\lambda\ge0$. In particular $\delta<0$ and $\Phi\le0$ would force the right side to be nonpositive. This expression extends to $h_*=0$ without division by the shift.

## Exhaustive verification

[verify.cpp](verify.cpp) uses four angular charts. Rotate
$$
 (a,b)=r\left(\frac{1-t^2}{1+t^2},\frac{2t}{1+t^2}\right)
$$
by multiples of a quarter-turn. Taking $|t|\le0.415>\sqrt2-1$ covers the disk with $0\le r\le1$. For each chart the four radial regions are

* $h_*\le1/5$ with $Z=1$, $0\le E\le1$,
* $h_*\le1/5$ with $E=1$, $0\le Z\le1$,
* $z\le1/5$ with $e\ge1/5$,
* $z\ge1/5$ with the full $e$ range.

The verifier rejects a box if an interval lower bound is positive for a quantity that must be nonpositive. At zero area the two replacements of $\sqrt P$ by $m$ or $-m$ are valid lower bounds and avoid differentiating the norm at its cusp.

In addition to direct evaluation, for two necessary nonpositive tests $f,g$ it can select any nonnegative dyadic multiplier $w$. Given the interval gradients over a box and intervals for the center values at $x_0$, the rejection criterion is
$$
 \inf(f(x_0)+wg(x_0)) >
 \sum_k R_k\sup|\partial_k f+w\partial_k g|.
$$
Here $R_k$ is the maximum distance of a coordinate from its rounded midpoint. This is the mean value theorem on a segment. A single test uses $w=0$. The multiplier, split axis and square root seed may be suggested by floating point. The inequality and all endpoint decisions use integers.

[dyadic.hpp](dyadic.hpp) uses outward endpoints at scale $2^{38}$ or $2^{40}$. A product uses signed 128-bit intermediates. The signed C++20 right shift gives floor division. Each square root seed is adjusted until the neighboring integer squares bracket the scaled radicand. The positive reciprocal uses integer floor and ceiling. The automatic first derivatives obey the product and chain rules. Clamps of $u_i,u_j$ to the unit interval in absolute value and of $1-r^2$ to nonnegative values are consequences of the parametrization. The derivative formulas use the underlying smooth expressions. An unresolved interval, including an inconclusive reciprocal, forces subdivision. Both children contain their common cut point. No depth or box limit is accepted as a proof.

The 38-bit run checked 25,032,204 boxes over the 16 charts. The second run checked 25,032,348. Both completed without an unresolved leaf.
