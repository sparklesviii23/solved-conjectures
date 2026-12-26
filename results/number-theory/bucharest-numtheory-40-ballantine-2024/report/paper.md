# Log-concavity of the unnormalized partition sums

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-numtheory-40-ballantine-2024/report) · Proposed proof

## Abstract

Let $E(n,j)$ be the sum of the elementary symmetric polynomial of degree $j$ over the partitions of $n$. The inequality $E(n,j)^2\geq E(n-1,j)E(n+1,j)$ is derived for $n\geq24$ when $j=1$, for $n\geq18$ when $j=2$, and for all positive $n$ when $j\geq3$. The large range uses the companion estimate for normalized sums. A direct coefficient calculation covers the initial values.

## Introduction

### The problem

For each partition of an integer, products of a fixed number of parts contribute to a total. The question compares three consecutive totals. A bound for the corresponding averages, combined with a bound for the number of partitions, gives the required inequality in the large range. Direct computation covers the remaining cases.

### Method

The product of two nonnegative log-concave sequences satisfies the same three-term inequality. The factors here are the partition number and the average contribution of a partition. Their ranges of validity determine the finite calculation.

## Passage from averages to totals

Let \(E(n,j)=\sum_{\lambda\vdash n} e_j(\lambda)\), and let \(p(n)\) count partitions. [Ballantine, Beck and Merca, Conjecture 4](https://arxiv.org/abs/2408.13346) asks for
\[
 E(n,j)^2\ \ge\ E(n-1,j)E(n+1,j)
\]
for integers \(j=1,n\ge24\), \(j=2,n\ge18\), and \(j\ge3,n\ge1\).

For \(j\ge n\) the left neighbor is zero. For \(1\le j<n,\ n\ge26\), [the proof of Conjecture 5(ii)](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-numtheory-41-ballantine-2024/report/paper.md) gives
\[
 \frac{E(n-1,j)E(n+1,j)}{E(n,j)^2}
 \le \frac{n^2-1}{n^2}\frac{p(n-1)p(n+1)}{p(n)^2}<1
\]
using [DeSalvo and Pak, Log-Concavity of the Partition Function](https://arxiv.org/abs/1310.7982). For the remaining \(n<26,\ j<n\), the elementary generating function recurrence given there suffices. The small exact run below also checks that the two stated exceptional-column thresholds cannot be lowered by one.

Run `python3 -I short.py` and compare [short.log](short.log). The full computational dependency for \(n\ge26\) is listed in [535](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-numtheory-41-ballantine-2024/report/paper.md), including the proof of the infinite ranges. The finite run alone would leave the unbounded middle range untreated.

## References and supporting material

Cristina Ballantine, George Beck, Mircea Merca, *Partitions and elementary symmetric polynomials -- an experimental approach* (2024), [arXiv:2408.13346](https://arxiv.org/abs/2408.13346).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[short.log](short.log) · [short.py](short.py)
