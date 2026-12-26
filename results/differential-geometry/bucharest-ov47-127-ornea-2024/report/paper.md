# Transverse Kähler forms obstruct non-Vaisman type

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-127-ornea-2024/report) · Proposed proof

## Abstract

A transverse Kähler metric for a holomorphic line foliation determines a closed semipositive form with prescribed kernel. In the compact non-Vaisman setting of the question, restriction to the normalization of a non-diagonal Hopf surface gives an obstruction to such a form. The argument uses the rank of the restricted form and does not require the foliation to arise from a logarithm.

## Introduction

### The problem

A transverse Kähler form would supply positive geometry in the directions across the foliation. Restricting such a form to a carefully chosen Hopf surface gives an obstruction. The argument explains how this detects failure of Vaisman type.

### Method

The kernel of the semipositive form is the tangent line to the foliation. A complex surface cannot have its two-dimensional tangent space inside this kernel. Positivity on the surface is therefore forced by a dimension count.

## Restriction to a Hopf surface

**Answer.** No, for compact manifolds of non-Vaisman type as in [Question 47.127](https://arxiv.org/abs/2208.07188). In fact the logarithmic origin of the one-dimensional holomorphic foliation is unnecessary.

**Argument.** A transversally Kähler structure gives a smooth closed semipositive real $(1,1)$-form $\beta$ whose kernel is exactly the complex tangent line to the foliation. For surfaces this is Kähler rank one by Lemma 39.6 in the book, and Proposition 39.7 implies Vaisman type.

For dimension at least three, apply Theorem 39.18 of the book to a non-Vaisman compact LCK manifold with potential. It contains a surface whose normalization is a non-diagonal Hopf surface $H$. Let $f:H\to M$ be the normalization followed by inclusion. On the inverse image of the smooth locus of the surface, $df$ has rank two. Its image cannot lie in the one-dimensional kernel of $\beta$. Thus $f^*\beta$ is a closed semipositive form which is nonzero off a proper analytic subset of dimension at most one. A Hopf surface is non-Kähler and $H^2(H,\mathbb R)=0$, so the form is exact and has square identically zero by integration and positivity. This puts $H$ in Kähler rank one even under the convention requiring nonvanishing off a curve. This contradicts the classification in the discussion preceding Proposition 39.7, which excludes non-diagonal Hopf surfaces.

**Scope and dependency.** This uses the normalized surface theorem as stated in the book and the surface classification, and extends the prior calculation for an individual Jordan Hopf surface. It does not claim that a particular metric already chosen on a manifold of Vaisman type must be Vaisman. A change of conformal gauge on a Vaisman manifold generally destroys parallelness of its Lee form while leaving the underlying manifold and logarithmic foliation unchanged.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)
