# A refined lower envelope for the last index

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-b-mot-5-merca-2025/report) · Partial result

## Abstract

For fixed $k\geq2$, put $\alpha=1-1/k$ and $c=\pi\sqrt{2/3}$. The spacing of successive powers suggests $M_k(d)\sim(\log d)^2/(\alpha c)^2$ for the last partition index within distance $d$ of a $k$th power. An unconditional estimate gives $\alpha c\sqrt{M_k(d)}\geq\log d+2\alpha\log\log d-O_k(1)$. The explicit constant in the lower limit is obtained by inversion. The matching upper estimate is conjectural.

## Introduction

### The problem

As the allowed distance from a perfect power grows, the last possible nearby partition number should move outward. Inverting the growth estimate for partitions gives a lower bound with a second logarithmic term. A matching upper bound is still missing.

### Method

Below the height where adjacent powers are more than $2d$ apart, their closed neighborhoods of radius $d$ cover the entire interval. This gives a deterministic lower bound. Above that height the locations of individual partition numbers inside the gaps become relevant.

## Inversion of the partition estimate

[Merca, Ono and Tsai, §3](https://arxiv.org/abs/2501.03754) request a conjectural asymptotic for each fixed $k\ge2$. Retain the archive's prediction $M_k(d)\sim(\log d)^2/(\alpha c)^2$, where $\alpha=1-1/k$, $c=\pi\sqrt{2/3}$. Its motivation is that at height $x$ adjacent $k$th powers have gap asymptotic to $kx^\alpha$. Here is a stronger **unconditional lower estimate**, resolving a logarithmic correction on the lower side:
$$\liminf_{d\to\infty}\{\alpha c\sqrt{M_k(d)}-\log d-2\alpha\log\log d\}
\ge \log(2/k)+\alpha\log(4\sqrt3)-2\alpha\log(\alpha c).$$

Take $Y=((2d/k)^{1/(k-1)}-1)^k$ for large $d$. Every integer between 1 and $Y$ is within $d$ of a $k$th power, since the containing interval between consecutive powers has length at most $k(Y^{1/k}+1)^{k-1}=2d$. If $N$ is the last index with $p(N)\le Y$, then $M_k(d)\ge N$ and $\log p(N)=\log Y+o(1)$ since $p(N+1)/p(N)\to1$. It follows that $\alpha\log Y=\log d+\log(2/k)+o(1)$. The Hardy–Ramanujan formula gives $\log N=2\log\log d-2\log(\alpha c)+o(1)$ and
$$\alpha c\sqrt N=\alpha\log p(N)+\alpha\log(4\sqrt3)+\alpha\log N+o(1).$$
Substitution proves the bound. The prediction still lacks an upper estimate. Typical spacings alone do not control rare near coincidences. A further problem is whether $\log\Delta_k(n)\ge(\alpha-o(1))\log p(n)$ holds even for $k=2$.

## References and supporting material

Mircea Merca, Ken Ono, Wei-Lun Tsai, *Do perfect powers repel partition numbers?* (2025), [arXiv:2501.03754](https://arxiv.org/abs/2501.03754).

[Problem statement](../problem.md) · [Earlier material](../answer.md)
