# LCK forbids all the intermediate pluriclosed powers and balanced metrics

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-89-ornea-2024/report) · Result from the literature

## Abstract

Let $M$ be a compact non-Kähler manifold of dimension $n>2$ admitting a locally conformally Kähler metric. The cited rigidity results and the differential-form argument exclude a balanced metric and a Hermitian form $\eta$ satisfying $\partial\bar\partial(\eta^p)=0$ for any $1\leq p\leq n-2$. The two metrics may be chosen independently. The power $p=n-1$ lies outside the obstruction.

## Introduction

### The problem

A compact complex manifold of dimension greater than two that is locally conformally Kähler but admits no Kähler metric faces restrictions on its other metrics. The cited results exclude balanced metrics and a range of differential conditions on powers of a Hermitian form. The last power has different behavior.

### Method

The differential equation for a power of a Hermitian form can be integrated against a test form of complementary degree. The scalar flow constructs test forms with controlled dissipation. The sign of the resulting integral is decisive.

## Statement of the problem

[Ornea–Verbitsky, Question 47.89, v6 pp. 695–696](https://arxiv.org/pdf/2208.07188v6) fixes a compact non-Kähler complex manifold of dimension $n>2$. Neither an SKT metric nor a balanced metric can coexist with an LCK metric. For **each** $1\le p\le n-2$, even a Hermitian metric $\eta$ with $\partial\bar\partial(\eta^p)=0$ is impossible on it if it admits LCK. The Gauduchon power $p=n-1$ is different and always available. As usual the question concerns positive powers below top degree. For $p\ge n$ the differential vanishes by degree.

The new input is [K. Liu and L. Zhang, *Lee periods and Vaisman rigidity on locally conformally Kähler manifolds*, Hexagon 2612.07753v2, Corollary 1.1, p. 2](https://hexagonmath.org/pdf/2612.07753v2). Hexagon is a separate archive with its own numbering. Below is a derivation specialized from their Sections 2–3. It uses only one auxiliary metric, shortens the regularization to powers $\le p$, and also proves the balanced case. It does not need the degenerate test form theorem. The latter case also follows directly by pairing the positive exact current of [Gentili–Otiman, Theorem 1.1](https://arxiv.org/abs/2612.03955) with the balanced power.

## Setup

Write $d\omega=\theta\wedge\omega$, $d\theta=0$ for the LCK metric. Assume either
\[
 1\le p\le n-2,\quad i\partial\bar\partial\eta^p=0,
 \qquad\text{or}\qquad
 p=n-1,\quad d\eta^{n-1}=0 .
\]
The argument proves $[\theta]=0$. Use $D=i\partial\bar\partial$, and $D_\theta u=e^fD(e^{-f}u)$ locally for $df=\theta$. Additive constants in $f$ cancel. Let $0<\epsilon\le1$ and define
\[
 B_j=\epsilon^{p-j}\eta^j,\quad
 Q_j(G)=\frac{B_j\wedge G^{n-j}}{G^n},\qquad 1\le j\le p.
\]
Wedge products are implicit. For a positive form $G$, let $H(G,x)>0$ be the unique root of $\sum_j H^j Q_j(G)=1$. This smooth homogeneous function of degree one defines the flow
\[
 \Omega=\omega+D_\theta u,\qquad
 \dot u=F=H(\Omega,x),\qquad u(0)=0.
\]
The following proof establishes existence for all positive times below. Put $W=\Omega/F$, $\alpha=\theta-d\log F$, $\sigma=i\alpha^{1,0}\wedge\alpha^{0,1}$. Then $dW=\alpha W$ and $\sum Q_j(W)=1$.

## Dissipation

Define
\[
 V=\int_X\left(\sum_j\frac n{n-j} B_j W^{n-j}-W^n\right)
   =\int_X\left(\sum_j\frac j{n-j} Q_j(W)\right)W^n.
\]
Thus $V$ is comparable with $\int W^n$ uniformly in $\epsilon$. Also $V(0)$ stays bounded since the defining equation bounds $F(0)$ away from zero. The first expression has zero derivative in the direction $W$, so only $Z=\dot\Omega/F$ contributes to $\dot W$ in
\[
 \frac{\dot V}n=\int_X Z\left(\sum_j B_jW^{n-j-1}-W^{n-1}\right).
\]
Locally $\varphi=f-\log F$ satisfies $d\varphi=\alpha$, $e^{-\varphi}W$ is Kähler, and
\[
 Z=e^\varphi D(e^{-\varphi})=\sigma-D\varphi,\qquad
 Z W^l=(l+1)\sigma W^l-\frac{D(W^l)}l \quad(l>0).
\]
When $l=0$ the term $B_{n-1}D\varphi$ integrates to zero, since $B_{n-1}$ is then closed and $i\bar\partial\varphi$ is a global one-form. Integration by parts for all other exponents gives
\[
 -\dot V/n=\int_X E W^n+
 \sum_{j\le \min(p,n-2)}\frac{\int_X(DB_j)W^{n-j-1}}{n-j-1},\qquad
 E=-\sum_j Q'_j(W)[\sigma].
\]
Indeed $EW^n=n\sigma W^{n-1}-\sum (n-j)B_j\sigma W^{n-j-1}$ by the normalization. The $j=p$ derivative term, if present, vanishes. For $j<p$ smoothness and compactness imply $\pm DB_j\le C\epsilon B_{j+1}$ in weak positivity. The whole error therefore has absolute value at most $C\epsilon V$ with constants independent of $\epsilon$.

Diagonalize $W$ in an $\eta$-unitary frame, with diagonal entries $1/x_i$. Write $\alpha^{1,0}=\sum_i a_i dz_i$ at that point. With $e_j$ denoting unnormalized elementary symmetric polynomials,
\[
 Q_j(W)=\frac{\epsilon^{p-j}}{\binom nj}e_j(x),\qquad
 E=\sum_{i,j}\frac{\epsilon^{p-j}}{\binom nj}
 |a_i|^2 x_i^2 e_{j-1}(x_{\widehat i})\ge0.
\]
These equalities follow by expanding principal minors of $W^{-1}$ and differentiating the inverse. Let $P_i=\prod_{k\ne i}x_k$. Since $e_p(x)\le\binom np$ and $p\le n-1$, AM–GM on all $p$-subsets omitting $i$ gives $P_i\le C$. Applying AM–GM to the $(p-1)$-subsets yields $e_{p-1}(x_{\widehat i})\ge c P_i^{(p-1)/(n-1)}\ge c'P_i^2$. Keeping only $j=p$ gives
\[
 |\alpha^{1,0}|_\eta\,\eta^n\le C\sqrt E\,W^n.
\]
At a minimum of $V(t)+\epsilon t$ on $[0,\infty)$ one has $V(t)\le V(0)$ and $-\dot V(t)\le\epsilon$, including a right derivative at zero. Thus $\int E W^n\le C\epsilon$, and Cauchy–Schwarz gives $\int |\alpha|_\eta\eta^n\le C\sqrt\epsilon$. Every such $\alpha$ represents $[\theta]$. Pair with any fixed smooth closed $(2n-1)$-form and send $\epsilon$ to zero. Poincaré duality gives $[\theta]=0$. A primitive $h$ makes $e^{-h}\omega$ Kähler.

## Why this scalar flow continues

Here constants are allowed to depend on the fixed $\epsilon$. The argument spells out the continuation step to avoid assuming convergence or long-time uniform ellipticity. In a $G$-unitary frame diagonalizing a Hermitian variation $K$ with eigenvalues $y_i$, expand
\[
 Q_j(G+sK,x(s))=\sum_{|I|=j} b_I(s)\prod_{i\in I}(1+s y_i)^{-1},
 \qquad b_I(s)=\frac{\epsilon^{p-j}}{\binom nj}\det(\eta(x(s))|_I).
\]
Use the fixed frame along a real coordinate line. The first two log derivatives of the $b_I$ are uniformly bounded. This follows by rescaling the exterior product of the selected frame vectors to unit coordinate length and using compactness of the unit simple vectors. Put $w_I=H^{|I|} b_I(0)$, $\mu=\sum |I|w_I$. Differentiation for fixed $x$ gives
\[
 \frac{\mu H_G[K]}H=\sum_I w_I\sum_{i\in I}y_i .
\]
Thus the linearization $H_G$ is strictly positive and bounded above in matrix order by $HG^{-1}\le n\epsilon^{1-p}\eta^{-1}$ using the $j=1$ summand. In particular short-time parabolic existence applies.

For a varying base point set $q=H'/H$, $l_I=(\log b_I)'$, $D_I=l_I-\sum_{i\in I}(y_i-q)$. Twice differentiating the root equation and using $\sum w_ID_I=0$ gives
\[
 \mu H''/H=-\sum w_I\left(D_I^2+l_I'+\sum_{i\in I}(y_i-q)^2+2ql_I\right).
\]
For fixed $x$ this proves concavity. If $K$ has zero coordinate trace, the $y_i$ straddle zero, so $R=\max_i|y_i-q|\ge |q|$. Writing $S=\mathrm{tr}_{\rm coord}G$, every singleton has $w_{\{i\}}\ge c H/S$ because $G\le S\,{\rm Id}$. Consequently $H''\le C H(1+R)-cH^2R^2/S\le C'S$. For a nonlinear path replace the left side by $H''-H_G[G'']$ by the chain rule.

The speed solves $\dot F=H_\Omega[D_\theta F]$. At a spatial extremum the first-order terms vanish and the coefficient of $F$ is bounded, by the upper linearization bound. The maximum principle bounds $F$ above and away from zero on every bounded time interval. The singleton term then bounds $\Omega$ from below. Locally let $G=e^{-f}\Omega=\widehat\omega+D(e^{-f}u)$, with $\widehat\omega=e^{-f}\omega$ Kähler. Homogeneity gives $\partial_t(e^{-f}u)=H(G,x)$. At a spatial maximum of the globally defined $\mathrm{tr}_\omega\Omega=\mathrm{tr}_{\widehat\omega}G$, choose $\widehat\omega$-normal coordinates. The first variations of $G$ have zero coordinate trace. Summing the preceding $H''$ estimate in real coordinate directions gives
\[
 \partial_t\mathrm{tr}_{\widehat\omega}G
 \le H_G[D\,\mathrm{tr}_{\widehat\omega}G]+C\,\mathrm{tr}_{\widehat\omega}G
\]
there. This uses $\partial_k\partial_{\bar k}G_{a\bar b}=\partial_a\partial_{\bar b}G_{k\bar k}$ and bounds the second derivatives of $\widehat\omega^{-1}$ by a fixed constant in these charts. The trace is therefore bounded on every bounded interval.

For completeness, near a putative finite endpoint the linearization is now uniformly elliptic on a fixed compact interval of positive matrices. The time derivative of $e^{-f}u$ solves a homogeneous local linear parabolic equation, so interior Krylov–Safonov gives a uniform Hölder bound away from the initial time. Apply [Tosatti–Wang–Weinkove–Yang, Theorem 1.2 and §2](https://arxiv.org/pdf/1402.0554) on each spatial slice to the concave equation with that time derivative as right side. The real Hessian is projected onto its complex-linear part, preserving positivity and trace up to a fixed factor. The projected Hessian plus background lies in the compact positive interval above, the coefficients are smooth on it, and $u$ is bounded by the speed bound. This gives a uniform interior spatial $C^{2,\beta}$ estimate. Interpolating with time Lipschitz continuity of the function gives time Hölder continuity of its spatial Hessian. Parabolic Schauder estimates on differentiated equations then give all higher bounds and continuation. A finite cover suffices at each step.

**Checks and scope.** With $p=1$ the regularization vanishes and $E=\sum |a_i|^2x_i^2/n$. With $p=n-1$ closedness of the balanced power is used precisely at exponent zero. Dropping that step for a Gauduchon power would give a false conclusion, as the Hopf surface in [420](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/differential-geometry/bucharest-b-ov-1-ornea-2024/report/paper.md) shows. The earlier potential-only argument did not treat arbitrary strict LCK. A further test outside this question is whether weaker degeneracy assumptions on $\eta$ suffice, for which the determinant bound above may fail.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../README.md)
