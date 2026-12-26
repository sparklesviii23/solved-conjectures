# Finite, separated Z-game solitons for every prime

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-b-cpz-1-cobeli-2015/report) · Proposed proof

## Abstract

Fix a prime $p$ and mark entries of the Z-game whose $p$-adic valuation is at least two. Each connected component of the marked set is finite and meets the initial row at exactly one point. The proposed proof traces large valuations to their parents and compares the time to extinction with the spacing of possible roots. The separation estimate allows all eight neighbors of a cell in the unshifted array.

## Introduction

### The problem

Mark each cell of the Z-game triangle where the square of a chosen prime divides the entry. The marked regions are finite and each contains exactly one starting cell. The proof controls their lifetime and separation even when diagonally adjacent cells count as neighbors.

### Method

The influence of an initial cell spreads by at most one column per step. A component can meet one from another root only if both survive until their regions of influence touch. The valuation bound rules out this timing.

## Lifetime and separation

For [Cobeli, Prunescu and Zaharescu, Conjecture 1](https://arxiv.org/abs/1511.04315), fix any prime \(p\). In the \(p\)-tomography, every connected component of the cells with exponent at least two contains exactly one initial cell, and is finite. This includes all the solitons \(S(p,g)\), \(g\ge2\), rooted at the distinct pure powers \(p^g\). The conclusion holds even if adjacency allows the eight neighbors in the unshifted array, hence also for the source's brick layout. The same separation holds for higher exponent thresholds.

As in [414](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-b-cpz-2-cobeli-2015/report/paper.md), index time from zero and columns from one. Follow parents of at least the child's exponent to assign each cell of exponent at least two to an initial root \(m\) with \(g=v_p(m)\ge2\). The path to a cell at time \(t\) stays in columns \([m-t,m]\) at that time. In fact
\[
                               t<T_g\le p^g-2 .
\]
Otherwise its path cell at time \(T_g\) would depend on an interval of length \(T_g+1<p^g\) containing \(m\). That interval has initial maximum exactly \(g\), so the uniform estimate (1) of 414 forces the path exponent to be at most one.

If two cells assigned to different roots \(m<n\) are equal or adjacent, write their times as \(t,u\) respectively. The second column is at least \(n-u\), and the first at most \(m\), giving \(u\ge n-m-1\). Since \(|u-t|\le1\), both times are at least \(n-m-2\). Write \(g_*=\min(v_p(m),v_p(n))\). Both roots are divisible by \(p^{g_*}\), so \(n-m\ge p^{g_*}\). The root of smaller valuation would have to survive to time \(p^{g_*}-2\) or later, a contradiction.

Thus different assigned sets cannot overlap or touch. Each is connected by its parent paths to its sole root, and the time and column bounds make it finite. The same argument applies to exponent at least \(b\) for any \(b\ge2\), using paths of exponent at least \(b\). This also covers a strict reading of “larger than two” as referring to the exponent, with roots of exponent at least three. As in the source's contrast with the surrounding texture, exponent-one cells are excluded from the soliton.

The argument does not assume that cones of different roots remain disjoint at arbitrary times. The upper time bound is used before the first possible contact. For an independent check of the force of that bound run `python3 -B check.py` from the source directory of paper 414 and compare [the exact checks](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-b-cpz-2-cobeli-2015/report/check.log). These finite checks are supplementary to the proof. A further test is to sharpen the uniform times to the exact extinction depths.

## References and supporting material

Cristian Cobeli, Mihai Prunescu, Alexandru Zaharescu, *A growth model based on the arithmetic Z-game* (2015), [arXiv:1511.04315](https://arxiv.org/abs/1511.04315).

[Problem statement](../problem.md) · [Earlier material](../proof.md)
