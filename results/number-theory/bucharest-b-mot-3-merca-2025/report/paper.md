# Lower bound on the stabilization exponent

**Pomirleanu Vlad-Andrei**

Bucharest report 526 · 25 December 2026 · Partial result

**Abstract.** As the exponent grows, the last partition number near a power is predicted to stabilize. The spacing of consecutive partition numbers forces any stabilization threshold to exceed a basic logarithmic estimate by a further logarithmic correction. Existence of the threshold remains open.

## Question and argument

[Merca, Ono and Tsai, Conjecture 3](https://arxiv.org/abs/2501.03754). Put $c=\pi\sqrt{2/3}$ and $L(d)=\max\{n:p(n)\le d+1\}$. For any $0<A<4/c^2$, all sufficiently large $d$ have
$$M_k(d)>L(d)\quad\text{for every integer }k\text{ with }2d+2\le2^k\le A d\log d.$$
Consequently any finite threshold $N_d$ for stabilization at $L(d)$ satisfies
$$N_d\ge1+\lfloor\log_2(A d\log d)\rfloor.$$
This proves the extra $\log_2\log d$ term of the lower estimate previously suggested by the numerical model.

Here is a proof using only the Hardy–Ramanujan asymptotic quoted in the source. Write $g_n=p(n)-p(n-1)$. This counts partitions with no ones, hence is nondecreasing for $n\ge2$ by increasing the largest part. For $h=\lfloor\epsilon\sqrt n\rfloor$, bound $g_n$ below and above by the backward and forward $h$-step average increments. After multiplying by $\sqrt n/p(n)$, the bounds tend to $(1-e^{-c\epsilon/2})/\epsilon$ and $(e^{c\epsilon/2}-1)/\epsilon$. Letting $\epsilon\downarrow0$ yields $g_n\sim cp(n)/(2\sqrt n)$. For $p(n)\le x<p(n+1)$, this gives
$$\min_j|p(j)-x|\le g_{n+1}/2=(c^2/4+o(1))\,x/\log x.$$
Apply it at $x=2^k$ in the displayed range. The error is uniform because $x\ge2d+2\to\infty$. The bound is below $d$, and the nearest partition number exceeds $d+1$.

Any finite stable value must be $L(d)$, since each fixed $n>L(d)$ is excluded as soon as $2^k>p(n)+d$. The lower bound does not give existence of a threshold. A direct attempt to reverse it fails because an upper bound on the local spacing gives no lower bound for distance to a specific power. A next test is a lower bound for the distance specifically at $2^k$.

## Sources and evidence

[Original question](https://arxiv.org/abs/2501.03754) · [Problem statement](../problem.md) · [Earlier material](../answer.md)
