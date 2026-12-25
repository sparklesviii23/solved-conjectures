# Overshoot above the proposed stable value

**Pomirleanu Vlad-Andrei**

Bucharest report 527 · 25 December 2026 · Partial result

**Abstract.** The proposed stable index is the last one accounted for by the power of one. Just below the predicted transition, powers of two can still produce much later indices. A lower bound on this excess explains why stabilization cannot begin too early.

## Question and argument

[Merca, Ono and Tsai, Conjecture 4](https://arxiv.org/abs/2501.03754). Let $c=\pi\sqrt{2/3}$ and fix $0<A<4/c^2$. With $k_d=\lfloor\log_2(A d\log d)\rfloor$, one has unconditionally
$$\liminf_{d\to\infty}
\frac{M_{k_d}(d)-L(d)}{\log d\log\log d}\ge \frac2{c^2}.$$
This gives the size of a guaranteed deviation just below the lower bound on the stabilization exponent. An infinite supremum is allowed.

Indeed, the [spacing proof](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-b-mot-3-merca-2025/report/paper.md) supplies a witness $p(n)$ within $d$ of $2^{k_d}$, so $\log p(n)=\log d+\log\log d+O(1)$. Also $\log p(L(d))=\log d+o(1)$ by the ratio of successive partition numbers. By Hardy–Ramanujan both indices are asymptotic to $(\log d/c)^2$. Subtract their log-asymptotic formulas to get
$$c(\sqrt n-\sqrt{L(d)})=\log\log d+O(1)+\log(n/L(d)).$$
Multiply by $(\sqrt n+\sqrt{L(d)})/c$ to obtain the assertion.

For fixed $d$, $M_k(d)\ge L(d)$ and any fixed $n>L(d)$ eventually drops out, since $m=0,\pm1$ cannot witness it and other powers have absolute value at least $2^k$. This identifies the only possible finite stable value. It does not exclude witnesses $n=n(k)$ escaping to infinity, the remaining gap. The next test is to control such moving indices even with base fixed at two.

## Sources and evidence

[Original question](https://arxiv.org/abs/2501.03754) · [Problem statement](../problem.md) · [Earlier material](../answer.md)
