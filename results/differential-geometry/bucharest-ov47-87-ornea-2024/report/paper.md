# A complete hyperbolic strict LCK quotient and the compact surface obstruction

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-87-ornea-2024/report) · Partial result under specified hypotheses

## Abstract

A quotient of hyperbolic space admits a complete metric that is both strictly locally conformally Kähler and negatively curved in every real two-plane. The construction works in each complex dimension $n\geq2$ and gives a noncompact manifold. A separate argument excludes the compact surface case. The question for compact manifolds of higher dimension remains open.

## Introduction

### The problem

A complete hyperbolic quotient gives a strictly locally conformally Kähler metric with negative sectional curvature in every complex dimension from two onward. These examples are noncompact. The compact surface case has a separate obstruction, and the higher-dimensional compact question remains open.

### Method

The quotient metric must be complete, and the Lee form must have a nonzero period. The first property follows from the covering geometry. The second can be checked on the loop induced by a generator of the deck group.

## Statement of the problem

[Question 47.87, Ornea–Verbitsky v6, p. 695](https://arxiv.org/pdf/2208.07188v6) asks for a manifold carrying a strict LCK structure and a metric of negative sectional curvature. Without a compactness condition the answer is **yes**, with the **same complete metric** in every complex dimension $n\ge2$. The surrounding discussion uses compactness implicitly in its group-theoretic obstructions. For compact complex surfaces the answer is **no**, using the 2026 class VII result below. The unrestricted compact higher-dimensional case remains a gap.

## Explicit complete example

Take $U=\{z\in\mathbb C^n:x=\mathrm{Re}\,z_n>0\}$ with the usual complex structure. The dilation $z\mapsto2z$ generates a free proper holomorphic action. It preserves
\[
 g=x^{-2}\sum_{j=1}^n |dz_j|^2 .
\]
This is the real upper half-space hyperbolic metric, complete of constant curvature $-1$. Directly, $t=\log x$ writes it as $dt^2+e^{-2t}g_{\mathbb R^{2n-1}}$. The radial and tangential curvatures are $-(e^{-t})''/e^{-t}=-1$ and $-((e^{-t})'/e^{-t})^2=-1$ with zero off-diagonal curvature-operator entries in the product frame. Finite-length paths with bounded $t$ cannot escape to infinity in the other variables, and escaping to unbounded $t$ costs infinite length. The quotient is therefore complete. Its fundamental two-form is $x^{-2}\omega_{\rm Euc}$ and its descended Lee form $-2d\log x$ integrates to $-2\log 2$ along a path to the dilate. For $n\ge2$ the Lee form is unique, so this is strictly LCK. Coordinates $t$ modulo $\log2$ and the remaining real coordinates divided by $x$ identify the quotient with $S^1\times\mathbb R^{2n-1}$. In particular compactness fails.

## Compact complex surfaces

Cartan–Hadamard forces asphericity. In fact no rational curve can occur in an aspherical LCK manifold, whether or not its homology class is nonzero: a nonconstant holomorphic map $\mathbb P^1\to M$ lifts to the universal cover. The lifted Lee form is exact, hence the lifted complex structure is Kähler. On a contractible manifold the Kähler form is exact, contradicting its strictly positive integral on that sphere.

Thus a compact example would be minimal. It is non-Kähler by the compact strict LCK obstruction. In the Enriques–Kodaira classification, minimal non-Kähler elliptic and Kodaira surfaces have Euler characteristic zero, as do class VII surfaces with $b_2=0$. All are excluded because a closed strictly negatively curved real four-manifold has positive Euler characteristic by the four-dimensional Gauss–Bonnet sign theorem. For the remaining minimal class VII surfaces with $b_2>0$, [X. Li, Theorem 1.2, p. 3](https://arxiv.org/pdf/2612.13323) gives a global spherical shell, following the [2026 GSS preprint](https://github.com/openai/math/tree/main/preprints/Global-Spherical-Shells-on-Minimal-Surfaces-of-Class-VII-September-24-2026). The central embedded $S^3$ of such a shell is nonseparating, so it pairs nontrivially with a closed transverse loop. This is impossible in an aspherical manifold. The preprint is used here as a theorem input.

**The compact case.** The hyperbolic construction does not compactify by adding translations in the horospheres: conjugating any nontrivial translation by successive inverse dilations produces elements tending to the identity, destroying discreteness. For closed manifolds in higher dimensions all classes with rational curves are excluded by the lifting argument. The known mapping torus cases of compact Vaisman type and their deformations are excluded by finite product covers, which either fail asphericity or contain $\mathbb Z^2$ in the fundamental group, contrary to Preissmann. The unresolved compact test is a strict LCK manifold outside those classes with contractible universal cover and no $\mathbb Z^2$ in its group.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)
