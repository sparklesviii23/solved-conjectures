# The Futaki invariant on toric Kato manifolds

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-54-ornea-2024/report) · Proposed counterexample

## Abstract

The Futaki character vanishes on locally conformally Kähler manifolds with potential by the cited theorem of Perri. The corresponding assertion for toric Kato manifolds admits a counterexample in complex dimension three. Starting with a symmetric construction, the calculation isolates the contribution of a blowup at a torus fixed point. This contribution changes the character from zero to a nonzero value.

## Introduction

### The problem

A toric blowup changes the balance of a geometric obstruction measured by the Futaki character. Computing the change at a fixed point produces a toric Kato example where the character is nonzero.

### Method

A symmetric initial configuration makes the initial character easy to evaluate. Blowing up a fixed point changes the local contribution associated with that point. The weights of the torus action determine the change.

## Statement of the problem

**Two answers to [Question 47.54](https://arxiv.org/abs/2208.07188).** Vanishing for LCK manifolds with potential is [Perri, Theorem 1.1](https://arxiv.org/abs/2609.25268), as recorded previously. Vanishing for all toric Kato manifolds fails already in complex dimension three.

## A symmetric initial construction

Blow up the origin in the unit ball $B\subset\mathbb C^3$. In the third standard chart the blowdown is $(u,v,w)\mapsto(uw,vw,w)$. Use the Kato embedding $\sigma(z)=(\epsilon z_1,\epsilon z_2,\epsilon z_3)$ in this chart, for $0<\epsilon<1/10$, defined on a neighborhood of the closed ball. It maps $0$ to the third exceptional coordinate point. This is a toric Kato datum in [Istrati–Otiman–Pontecorvo–Ruggiero, Definition 3.1](https://arxiv.org/abs/2010.14854). Indeed the torus automorphism intertwining the chart is $(t_1,t_2,t_3)\mapsto(t_1t_3,t_2t_3,t_3)$, unimodular. Denote the glued manifold by $X$. The circle with weights $(1,-1,0)$ commutes with the gluing and swapping the first two coordinates reverses its generator $V$. Biholomorphic invariance and linearity give $F_X(V)=0$.

Blow up the first exceptional coordinate point $p=[1:0:0]$, disjoint from the image of the gluing embedding. This amounts to a second toric blowup of the original ball over zero, with the same embedding lifted unchanged. Thus $\widehat X=\mathrm{Bl}_pX$ is also toric Kato. Both modifications admit Kähler metrics as restrictions of projective blowups, hence both resulting manifolds admit LCK by Theorem 1.5 of the toric Kato paper. The circle lifts to the blowup.

## Local computation

For the ordinary Futaki–Hattori–Ornea character in the question, the change under an equivariant point blowup is a universal nonzero factor times the change in $\int c_1^{S^1}(TM)^{n+1}$, with the degree-two circle parameter suppressed. To see the normalization independently, choose a circle-invariant volume density $\Omega$. On $\det TM$ it defines an invariant Chern connection with curvature proportional to $\mathrm{Ric}_\Omega$. The moment endomorphism, the difference between the infinitesimal action and covariant differentiation, is, up to sign and the fixed generator convention, $\sum_j\partial_j V^j + V\log\Omega=\mathrm{div}_\Omega V$ in coordinates (take $V$ of type $(1,0)$). Thus the equivariant first Chern form is a normalized curvature plus this normalized zero-form times the circle parameter. Its $(n+1)$st power integrates to a nonzero constant times the parameter times $\int\mathrm{div}_\Omega V\,\mathrm{Ric}_\Omega^n$, precisely the character in Perri's Definition 2.5. No Kähler assumption enters this identity.

By the circle localization formula of Atiyah–Bott–Berline–Vergne on compact oriented manifolds, every unchanged fixed component contributes identically before and after the blowup. An isolated fixed point of weights $(a,b,c)$ contributes $(a+b+c)^4/(abc)$ in dimension three after dividing by the circle parameter. In the first exceptional chart the coordinates $(z_1,z_2/z_1,z_3/z_1)$ have weights $(1,-2,-1)$, pairwise distinct and nonzero. Its contribution is $8$. The new exceptional projective plane therefore has exactly three isolated fixed points. The weight triples, obtained by retaining one weight and subtracting it from the others, are
\[
 (1,-3,-2),\quad (3,-2,1),\quad (2,-1,-1).
\]
The sum is $256/6-16/6+0=40$. Hence the change is $32$ in these units and $F_{\widehat X}(\widehat V)\ne0$. All other fixed loci, including any positive-dimensional ones, cancel in the comparison. The symmetry argument was used only on $X$, since the second blowup breaks that symmetry.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../README.md)
