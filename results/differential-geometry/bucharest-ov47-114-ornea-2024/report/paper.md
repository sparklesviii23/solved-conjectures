# No pluriclosed positive powers on Hopf manifolds

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-114-ornea-2024/report) · Proposed proof

## Abstract

Let $M$ be a Hopf manifold of complex dimension $n>2$. The proposed obstruction excludes a Hermitian form $\omega$ with $\partial\bar\partial(\omega^p)=0$ for every exponent in the range $1\leq p\leq n-2$. Passing to a primary cover and pairing the lifted form with a positive cycle reduces the question to a contradiction between positivity and an integral identity. The upper endpoint leaves the Gauduchon power outside the obstruction.

## Introduction

### The problem

A Hermitian metric gives a sequence of differential forms by taking powers of its fundamental form. On Hopf manifolds, integration against a positive cycle obstructs the required differential equation. The same obstruction applies throughout the specified range of powers.

### Method

A positive form has a strictly positive integral on a positive cycle of the appropriate dimension. The same integral must vanish when the differential equation and the exactness certificate are both imposed.

## The positive-cycle obstruction

**Claim.** For every Hopf manifold of dimension $n>2$, no Hermitian form satisfies $\partial\bar\partial(\omega^p)=0$ for any $1\le p\le n-2$. This answers both parts of [Question 47.114](https://arxiv.org/abs/2208.07188), extending the previously recorded $p=1$ obstruction.

**Reduction.** Pass to a primary cover if necessary. A Hopf manifold has embedded Hopf submanifolds in all dimensions $1,\ldots,n-1$. Indeed put its contraction in convergent Poincaré–Dulac normal form. Order coordinates by decreasing modulus of the eigenvalues, with lower triangular Jordan blocks. Every resonant nonlinear monomial in a component uses only earlier coordinates, since the modulus of a product of two or more factors is strictly less than each factor. Thus setting an initial segment of the coordinates to zero gives an invariant subspace with contracting automorphism. The local conjugacy extends over the attracting basin by iteration (the triangular model tends to zero by induction on the components). See also the prior OV47-124 note §4. Restrict $\omega$ to dimension $m=p+2$ and call the resulting Hopf manifold $H$. There is a compact complex submanifold $Z$ of codimension two in $H$.

**Exactness certificate.** The real integration current $[Z]$ of type $(2,2)$ is $d$-exact, since $H^4(H,\mathbb R)=0$ by the cyclic covering spectral sequence for $\mathbb C^m\setminus0$ ($m\ge3$). Also
\[
H_{\bar\partial}^{0,3}(H)=H_{\bar\partial}^{1,2}(H)=0 .
\]
For the first equality use Theorem 27.9 of the book. For the second, apply Mall's theorem 26.20 to $\Omega^1$ when $m\ge4$. For $m=3$ Serre duality gives its dual $H^1(H,\Omega^2)$, zero by Theorem 26.20 and Proposition 27.12. The hypotheses on extension hold since the pullbacks are exterior powers of the trivial cotangent bundle on punctured affine space (Claim 27.14 and Proposition 27.16).

Write $[Z]=dT$ with $T$ real of degree three. Its $(3,0)$ piece is $\partial$-closed, hence $\partial U^{2,0}$ by the first vanishing and conjugation, using the Dolbeault theorem for currents. Subtract $d(U+\bar U)$ to kill the extreme pieces. The remaining $(2,1)$ piece is now $\partial$-closed, so equals $\partial V^{1,1}$ by the second vanishing. Its conjugate supplies the other piece. Thus $[Z]=\partial\bar\partial(\bar V-V)$. Pairing with $\omega^{m-2}$ gives zero by integration by parts but also $\int_Z\omega^{m-2}>0$, a contradiction. No assertion is made for the Gauduchon exponent $n-1$.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../README.md)
