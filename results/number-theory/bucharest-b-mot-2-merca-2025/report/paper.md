# Exact powers and growth of the last exceptional index

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-b-mot-2-merca-2025/report) · Partial result

## Abstract

Let $M_k(d)$ be the supremum of the indices for which the partition number is within $d$ of a $k$th power. A fixed finite family of congruences with moduli coprime to six cannot exclude all sufficiently large candidate indices even for $d=0$. The argument uses simultaneous congruences for the partition function. The exact-power assertion and the proposed subpolynomial upper bound for $M_k(d)$ remain open.

## Introduction

### The problem

Can a partition number beyond the initial cases be an exact perfect power? Any fixed collection of congruence tests with moduli coprime to six leaves infinitely many apparent candidates. This paper explains the limitation of that method and the separate question about growth of the last close encounter.

### Method

The construction makes the partition number congruent to one at all the test moduli. A further prime, chosen outside those moduli, occurs to exponent one. Thus the same index passes every prescribed test and fails to be an actual power.

## Limits of fixed congruence tests

[Merca, Ono and Tsai, Conjecture 2](https://arxiv.org/abs/2501.03754) asks for $M_k(0)=1$ and $M_k(d)=o(d^\varepsilon)$ for every fixed $k\ge2$ and $\varepsilon>0$, where $M_k(d)=\sup\{n:\Delta_k(n)\le d\}$. Both universal conclusions remain unproved.

**A quantitative obstruction to finite congruence tests.** For every fixed integer $M>1$ with $(M,6)=1$, there are $\gg_M\sqrt X/\log X$ indices $n\le X$ for which $p(n)$ is congruent to an exact power of every exponent modulo $M$, yet is not a perfect power of any exponent. Choose a prime $\ell\ge5$ not dividing $M$. Prescribe $p(n)\equiv1\bmod M$ and $p(n)\equiv\ell\bmod\ell^2$. Apply [Choi, Theorem 1.1](https://arxiv.org/abs/2612.33236) at modulus $M\ell^2$. The first condition is compatible with every exponent and the second gives valuation one. The same proof works with any finite collection of test moduli prime to six by taking their least common multiple. In particular these tests leave infinitely many false positives, even when all exponents are considered simultaneously.

For the growth assertion, [528](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-b-mot-5-merca-2025/report/paper.md) sharpens the necessary logarithmic lower bound. An upper bound needs estimates controlling small distances for **all** large indices. A test at $M=5,\ell=7$ uses $p(n)\equiv1\bmod5$, $p(n)\equiv7\bmod49$. The next analytic problem is to rule out bounded distances on the indices left by growing local tests.

## References and supporting material

Mircea Merca, Ken Ono, Wei-Lun Tsai, *Do perfect powers repel partition numbers?* (2025), [arXiv:2501.03754](https://arxiv.org/abs/2501.03754).

[Problem statement](../problem.md) · [Earlier material](../answer.md)
