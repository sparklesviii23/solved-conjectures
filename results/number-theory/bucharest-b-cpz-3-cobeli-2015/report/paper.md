# The exact value after each power of two

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-b-cpz-3-cobeli-2015/report) · Proposed proof

## Abstract

Let $W(m)$ be the western entry of the Z-game in row $m$, with the initial row numbered one. For $m=2^g+1$, $g\geq0$, the formula is $W(m)=m/D$, where $D$ is the greatest square divisor of $m$. Modulo two the difference operator at time $2^g$ has only its two endpoint terms. The squarefree-edge estimate then determines the exact valuation at each prime.

## Introduction

### The problem

At a power-of-two step in the Z-game, almost all starting entries cancel in pairs when the exponents are read modulo two. The edge value can therefore be obtained directly from the step number plus one by dividing out its largest square factor.

### Method

At time $2^g$ the intermediate binomial coefficients vanish modulo two. Hence the ends of the initial interval determine the parity of the answer. Squarefreeness changes this parity calculation into an exact formula.

## Parity and the edge estimate

[Cobeli, Prunescu and Zaharescu, Conjecture 3](https://arxiv.org/abs/1511.04315) holds for every integer \(g\ge0\). In fact if \(D\) is the largest square dividing \(m=2^g+1\), then \(W(m)=m/D\). Thus the operation keeps precisely the primes of *odd* exponent.

For each prime \(p\), pass to \(A_t(k)=v_p(Z_{t+1,k})\), where \(Z_{1,k}=k\). Absolute difference is addition modulo two. Hence the row at time \(t\), reduced modulo two, is the image of the initial exponent row by \((1+E)^t\), where \(E\) shifts forward one position. At \(t=2^g\) this polynomial reduces to \(1+E^{2^g}\). Consequently
\[
             v_p(W(m))\equiv v_p(1)+v_p(m)=v_p(m)\pmod 2.
\]
By the [uniform estimate and western-edge proof in 414](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-b-cpz-2-cobeli-2015/report/paper.md), the left side belongs to \(\{0,1\}\) without a size restriction. This proves the claimed identity, including \(g=0\).

More generally, on **every** row, \(W(m)\) is the squarefree kernel obtained by removing the largest square dividing
\[
                         \prod_{d\in S(m-1)}(d+1),
\]
where \(S(t)\) contains all sums of subsets of the distinct binary powers in \(t\). This follows by the same calculation with the full binary expansion. It also indicates why an analysis restricted to \(2^g+1\) does not by itself answer all of Sloane's completeness question.

Parity alone would leave arbitrary extra square factors. The extra estimate in 414 is essential. Run `python3 -B check.py` from the source directory of paper 414 and compare [the exact checks](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-b-cpz-2-cobeli-2015/report/check.log). These finite checks are supplementary to the proof. A further test is to sharpen the uniform times to the exact extinction depths.

## References and supporting material

Cristian Cobeli, Mihai Prunescu, Alexandru Zaharescu, *A growth model based on the arithmetic Z-game* (2015), [arXiv:1511.04315](https://arxiv.org/abs/1511.04315).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)
