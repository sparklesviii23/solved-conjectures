# Filtrability of torsion-free sheaves

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-116-ornea-2024/report) · Proposed proof

## Abstract

A coherent torsion-free sheaf embeds in its reflexive hull and agrees with it at the generic point. For the non-diagonal Hopf manifolds and the compact locally conformally Kähler manifolds with potential in the stated dimensions, a cited cone theorem supplies a filtration of the hull. Intersection with the original sheaf preserves coherence and the generic rank bound for each quotient. This gives the required filtration without local freeness.

## Introduction

### The problem

A torsion-free sheaf may fail to be a vector bundle along a singular set. Passing to its reflexive hull makes a filtration available. Intersecting each stage with the original sheaf brings the filtration back while preserving the required ranks.

### Method

Intersecting a filtration with a subsheaf gives injections on successive quotients. The generic rank can only decrease under these injections. This isolates the precise part of the proof that requires the reflexive case.

## Intersection with the reflexive filtration

**Problem.** Both classes in [Question 47.116](https://arxiv.org/abs/2208.07188), non-diagonal Hopf manifolds and compact LCK manifolds with potential of complex dimension at least three. Definition 27.48 requires a finite coherent filtration with successive quotients of generic rank at most one.

**Proof using the cited preprint.** [Ornea–Verbitsky, Theorem 1.8 and Corollary 11.30](https://arxiv.org/abs/2606.06072) give such a filtration for reflexive sheaves on a cone quotient of dimension at least three. The dimension hypothesis permits the Hopf embedding theorem for LCK manifolds with potential (book Theorem 13.21, also discussed in §1.1 of the preprint). Smooth submanifolds are normal and are cone quotients as in the preprint's §5. A Hopf manifold is itself in this class. Pulling a reflexive sheaf to the open cone preserves reflexivity since the covering is locally biholomorphic, and equivariant filtrations descend.

Let $F$ now be an arbitrary torsion-free coherent sheaf. It injects into the reflexive hull $G=F^{**}$ on the smooth manifold. Given $0=G_0\subset\cdots\subset G_r=G$, put $F_i=\ker(F\to G/G_i)$. These are coherent, $F_0=0,F_r=F$, and $F_i/F_{i-1}\hookrightarrow G_i/G_{i-1}$, so have rank at most one. This closes the torsion-free gap in the previous record without any extension theorem for the original sheaf. One may saturate the filtration in $F$ and discard repetitions if torsion-free rank-one factors are desired.

**Dependency.** This is a deduction from the stated reflexive theorem of the June 2026 preprint, whose full proof is not independently checked here.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../README.md)
