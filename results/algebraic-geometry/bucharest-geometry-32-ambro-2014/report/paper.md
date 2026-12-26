# Positivity of the global alpha invariant

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/algebraic-geometry/bucharest-geometry-32-ambro-2014/report) · Proposed proof

## Abstract

Let $(X,B)$ be a proper log pair with positive minimal log discrepancy over an algebraically closed field of characteristic zero. Fix a $\mathbb Q$-Cartier divisor $L$ with a nonempty multiple. The proposed proof gives a positive lower bound for the log canonical thresholds of the effective divisors in the specified rational linear system. A degree estimate on a projective resolution supplies a bound uniform in the multiple of $L$.

## Introduction

### The problem

The alpha invariant measures how singular divisors in a fixed class can become before a threshold fails. Passing to a projective resolution makes it possible to control their degrees. This gives a positive lower bound for each fixed pair.

### Method

The degree of an effective representative can grow with the multiple of the divisor. Dividing by the same multiple restores the scale of the original class. The estimate on the resolution must be uniform after this division.

## The uniform threshold

**Problem.** In [Ambro, Question 2.11](https://arxiv.org/abs/1411.2770), pp. 8–9, $X$ is proper over an algebraically closed field of characteristic zero, $(X,B)$ a log variety with positive minimal log discrepancy, $L$ a fixed $\mathbb Q$-Cartier divisor with some nonempty multiple. Prove a positive lower bound for all $\operatorname{lct}(X,B;D_n/n)$, $D_n\in |nL|$. The earlier ledger concerned the anticanonical nef and big case.

**Proof.** By Chow's lemma followed by projective resolution and principalization take a smooth projective birational model $f:Y\to X$ on which
$K_Y+B_Y=f^*(K_X+B)$ and $\operatorname{Supp}B_Y$ has simple normal crossings. One may first resolve a projective variety dominating $X$, then resolve the support of the resulting crepant boundary. All coefficients are strictly below one. Set $S=\operatorname{Supp} B_Y$ reduced, and choose $0<\delta\le1$ with $B_Y\le(1-\delta)S$. Negative coefficients cause no difficulty.

Choose $H$ very ample on $Y$, $d=\dim X\ge1$, and $b=(f^*L\cdot H^{d-1})$. For every $D_n$ the effective divisor $T=f^*D_n/n$ has $H$-degree $b$. If $b=0$, all such divisors are zero and the thresholds are infinite. For $b>0$, $(Y,T/b)$ is log canonical by the smooth-case degree bound immediately after Question 2.11 in Ambro. Indeed, the multiplicity at any closed point is at most $b$ by intersecting with $d-1$ general hyperplanes through it. The usual smooth multiplicity bound for lct follows also by restricting through the point to a general smooth curve and applying inversion of adjunction successively. Hence both $(Y,S)$ and $(Y,T/b)$ are log canonical, and convexity of the discrepancy inequalities gives
\[
B_Y+\delta T/b \ \le\ (1-\delta)S+\delta T/b.
\]
The left boundary is sub-log-canonical, so by crepant pullback $(X,B+\delta D_n/(nb))$ is log canonical. Taking both infima proves $\gamma\ge\delta/b>0$. Dimension zero is immediate.

**Verification.** The bound uses the degree of the *total* pullback including exceptional divisors. No generation, nefness or projectivity of $X$ was used. This is a fixed-pair bound with no claim of uniform dependence on dimension and mld alone.

## References and supporting material

Florin Ambro, *Variation of log canonical thresholds in linear systems* (2014), [arXiv:1411.2770](https://arxiv.org/abs/1411.2770).

[Problem statement](../problem.md) · [Earlier material](../README.md)
