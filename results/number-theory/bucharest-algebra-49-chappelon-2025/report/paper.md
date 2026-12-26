# Leaf density in the numerical semigroup tree

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-algebra-49-chappelon-2025/report) · Result from the literature

## Abstract

The children of a numerical semigroup are obtained by deleting minimal generators above its Frobenius number. Let $t(g,0)$ count the vertices of genus $g$ with no children and let $N(g)$ count all vertices at this level. Two asymptotic formulas of O’Dorney give $t(g,0)/N(g)\to(3-\sqrt5)/2$. The cancellation of their common leading constant also gives the strict comparison of the limit with $1/2$.

## Introduction

### The problem

Each branch of the numerical semigroup tree records a permissible deletion. A leaf is a semigroup from which no such deletion is possible. Applying O’Dorney’s counting theorem shows that the fraction of leaves approaches about 38.2 percent as the number of gaps grows.

### Method

The estimates for the total population and for leaves have the same leading constant. Their exponents differ by two. Taking the quotient eliminates the unknown constant.

## The degree distribution

Both parts of Problem 4.6 have affirmative answers. In [Evan O'Dorney, *Degree asymptotics of the numerical semigroup tree*, Theorems 1–2, pp. 1–2](https://arxiv.org/pdf/2403.13120#page=2), $N(g)$ is the number of numerical semigroups of genus $g$, and $t(g,h)$ counts those with $h$ children under removal of elements exceeding the Frobenius number. Such a removal preserves closure exactly for minimal generators. Thus the leaf numerator is precisely $t(g,0)$ and the denominator is $N(g)$, with no restriction on multiplicity or Frobenius number.

Theorem 2 gives $t(g,0)=S\varphi^{g-2}+o(\varphi^g)$ by taking the $h=0$ summand of its absolute-error estimate. Theorem 1 gives $N(g)=S\varphi^g+o(\varphi^g)$ with $S>0$, so
\[
\lim_{g\to\infty}\ell(g)/n(g)=\varphi^{-2}=(3-\sqrt5)/2<1/2.
\]
The archived values through genus 47 do not by themselves imply convergence. The theorem supplies that step. This is a literature resolution, not a new asymptotic theorem.

The original question appears in [ALGEBRA-49](https://arxiv.org/abs/2507.15006). The prior comparison uses [the archived write-up](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-algebra-49-chappelon-2025/README.md) and [the ledger](https://github.com/sparklesviii23/solved-conjectures/blob/main/README.md).

## References and supporting material

Jonathan Chappelon, Jorge L. Ramírez Alfonsín, Dumitru I. Stamate, *Numerical semigroup tree: type-representation* (2025), [arXiv:2507.15006](https://arxiv.org/abs/2507.15006).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)
