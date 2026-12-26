# Overshoot above the proposed stable value

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-b-mot-4-merca-2025/report) · Partial result

## Abstract

Let $c=\pi\sqrt{2/3}$, $0<A<4/c^2$ and $k_d=\lfloor\log_2(A d\log d)\rfloor$. For the partition index $M_{k_d}(d)$ and the predicted stable value $L(d)$, the lower limit of $(M_{k_d}(d)-L(d))/(\log d\log\log d)$ is at least $2/c^2$. The witness comes from the power $2^{k_d}$. The bound permits an infinite supremum.

## Introduction

### The problem

The proposed stable index is the last one accounted for by the power of one. Just below the predicted transition, powers of two can still produce much later indices. A lower bound on this excess explains why stabilization cannot begin too early.

### Method

The power $2^{k_d}$ has size comparable to $d\log d$. Inverting the leading growth of the partition function at this height and at height $d$ produces two indices. Their difference contains a term of order $\log d\log\log d$.

## The deviation from the stable index

[Merca, Ono and Tsai, Conjecture 4](https://arxiv.org/abs/2501.03754). Let $c=\pi\sqrt{2/3}$ and fix $0<A<4/c^2$. With $k_d=\lfloor\log_2(A d\log d)\rfloor$, one has unconditionally
$$\liminf_{d\to\infty}
\frac{M_{k_d}(d)-L(d)}{\log d\log\log d}\ge \frac2{c^2}.$$
This gives the size of a guaranteed deviation just below the lower bound on the stabilization exponent. An infinite supremum is allowed.

Indeed, the [spacing proof](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-b-mot-3-merca-2025/report/paper.md) supplies a witness $p(n)$ within $d$ of $2^{k_d}$, so $\log p(n)=\log d+\log\log d+O(1)$. Also $\log p(L(d))=\log d+o(1)$ by the ratio of successive partition numbers. By Hardy–Ramanujan both indices are asymptotic to $(\log d/c)^2$. Subtract their log-asymptotic formulas to get
$$c(\sqrt n-\sqrt{L(d)})=\log\log d+O(1)+\log(n/L(d)).$$
Multiply by $(\sqrt n+\sqrt{L(d)})/c$ to obtain the assertion.

For fixed $d$, $M_k(d)\ge L(d)$ and any fixed $n>L(d)$ eventually drops out, since $m=0,\pm1$ cannot witness it and other powers have absolute value at least $2^k$. This identifies the only possible finite stable value. It does not exclude witnesses $n=n(k)$ escaping to infinity, the remaining gap. A remaining problem is to control such moving indices even with base fixed at two.

## References and supporting material

Mircea Merca, Ken Ono, Wei-Lun Tsai, *Do perfect powers repel partition numbers?* (2025), [arXiv:2501.03754](https://arxiv.org/abs/2501.03754).

[Problem statement](../problem.md) · [Earlier material](../answer.md)
