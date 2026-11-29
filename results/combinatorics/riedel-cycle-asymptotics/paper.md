# Three asymptotics for random cycle structures

**Pomirleanu Vlad-Andrei**

## Abstract

We resolve three expectation conjectures of Marko Riedel about nested cycle partitions and permutations whose set of cycle lengths is an initial interval. For a uniform nested cycle partition, the number of components has mean asymptotic to $e^{-\gamma/2}\sqrt n$. For a uniform permutation under the interval restriction, both the number of distinct lengths and the total number of cycles have mean asymptotic to $\sqrt{2n}$. The same estimates show that the fraction of permutations satisfying the interval restriction has logarithm asymptotic to $-\sqrt{n/2}\log n$, rather than a negative constant times $n^{2/3}$. The arguments are analytic; finite exact replays and limited Lean source accompany the manuscript.

## 1. Nested cycle partitions

In a nested component, the constituent directed cycles have distinct lengths and are nested in decreasing order. Consequently the exponential generating functions for one component and for a set of components, with $u$ marking the components, are
$$
Q(z)=\prod_{j\ge1}\left(1+\frac{z^j}{j}\right)-1,
\qquad Z(z,u)=\exp(uQ(z)).
$$
This is Riedel's model [1], recorded in OEIS A392471 and A308338. Write $Z_n(u)=[z^n]Z(z,u)$ and let $X_n$ count the components of a uniformly sampled partition of $n$ labels.

**Theorem 1.** Let $\gamma$ denote Euler's constant. Then $\mathbb E X_n\sim e^{-\gamma/2}\sqrt n$. For each fixed $\eta>0$, the probability of $\big|X_n/\sqrt n-e^{-\gamma/2}\big|>\eta$ is at most $\exp(-c_\eta\sqrt n)$ for all sufficiently large $n$.

**Proof.** Put $A=e^{-\gamma}$. First, $[z^j]Q(z)\to A$. This is the classical distinct-cycle-length coefficient limit [4]; for completeness, define
$$
H(z)=(1+z)e^{-z}\exp\left(\sum_{m\ge2}
 \left[\log(1+z^m/m)-z^m/m\right]\right).
$$
The logarithmic corrections are absolutely summable in the norm given by the sum of absolute coefficients, because their norms are bounded by $\sum_{\ell\ge2} 1/(\ell m^\ell)=O(m^{-2})$. Thus $H$ has absolutely summable coefficients. The identity $1+Q(z)=H(z)/(1-z)$ shows that the positive-index coefficients of $Q$ are partial sums of the coefficients of $H$. Their limit is
$$
H(1)=\lim_{N\to\infty}(N+1)\exp\left(-\sum_{m=1}^N\frac1m\right)=A.
$$

For each fixed $u>0$, we claim
$$
\log Z_n(u)=2\sqrt{uAn}+o(\sqrt n).
$$
For the upper bound, take $r=1-\sqrt{uA/n}$. Positivity gives $Z_n(u)\le r^{-n}e^{uQ(r)}$, and $H(r)\to A$ gives the desired upper bound on the logarithm. For the lower bound, fix $0<\epsilon<A$ and take $m_0$ such that $[z^j]Q\ge A-\epsilon$ for every $j\ge m_0$. With $k=\lfloor\sqrt{u(A-\epsilon)n}\rfloor$, compositions with every part at least $m_0$ give
$$
Z_n(u)\ge \frac{(u(A-\epsilon))^k}{k!}
\binom{n-km_0+k-1}{k-1}.
$$
The numerator product in the binomial has $k-1$ factors of size $n+O(k)$, hence logarithm $(k-1)\log n+O(k^2/n)$. Stirling's formula then gives the logarithmic lower bound $2\sqrt{u(A-\epsilon)n}+o(\sqrt n)$. Let $\epsilon\downarrow0$.

The normalized log moment-generating functions $\log(Z_n(e^t)/Z_n(1))/\sqrt n$ are convex in $t$ and converge pointwise to $2\sqrt A(e^{t/2}-1)$. Bounding the derivative at zero by the secants at $-h,0,h$, and letting $n\to\infty$ before $h\downarrow0$, gives the asserted expectation. Exponential Markov bounds with small fixed positive and negative $t$ give the two concentration tails. $\square$

## 2. Permutations with all lengths up to a cutoff

Let a permutation be *interval-restricted* if its represented cycle lengths are precisely $\{1,\ldots,m\}$ for some $m$. Choose uniformly from these permutations on $n$ labels, rather than uniformly over $m$. Write $M$ for the number of represented lengths, $C$ for the total number of cycles and $J=C-M$ for the number of extra cycles. This is the distribution in Riedel's notes [2,3], associated with A393036 and A392215. Let $K$ be the largest integer with $t_K\le n$, where $t_m=m(m+1)/2$.

**Theorem 2.** As $n\to\infty$,
$$
\mathbb E M=K+O(K/\log K),\qquad
\mathbb E C=K+O(K/\log K),\qquad
\mathbb E J=O(K/\log K).
$$
In particular the exact leading coefficient in both expectation conjectures is $\sqrt2$. For a large enough constant $L$, the probability that either $|M-K|$ or $|C-K|$ exceeds $LK/\log K$ is $\exp(-\Omega(K/\log K))$.

**Theorem 3.** If $A_n$ is the number of interval-restricted permutations, then
$$
\log(A_n/n!)=-\log(K!)+O(K/\log K)
       \sim -\sqrt{n/2}\log n.
$$
In particular the separate numerical prediction in [2] of a leading $n^{2/3}$ term in this logarithm is false. This is a logarithmic asymptotic, not a relative-error estimate for $A_n$.

**Proof of Theorems 2 and 3.** Put
$$
B_m(z,w)=\prod_{j=1}^m\sum_{\ell\ge0}
       \frac{w^\ell z^{j\ell}}{j^\ell(\ell+1)!},
\qquad W_m(w)=\frac{[z^{n-t_m}]B_m(z,w)}{m!}.
$$
Indeed the contribution of size $j$ in the marked cycle series is $\exp(wz^j/j)-1$. Extracting $wz^j/j$ for each required size leaves a weight $w^J$, not $w^C$. Write $Z=\sum_{m=1}^K W_m(1)=A_n/n!$. The term $W_K(1)$ is at least $1/(2K\,K!)$: if $n=t_K$, take no repeats; otherwise $r=n-t_K\in[1,K]$, so one extra cycle of length $r$ contributes exactly $1/(2r\,K!)$.

For each $1\le m\le K$ set $d=K-m$, $r=n-t_m$, $x=K^{1/m}$ and $S_m=\sum_{j=1}^m x^j/j$. For $K\ge3$, positivity and $(\ell+1)!\ge\ell!$ give
$$
K!W_m(w)\le e^{wS_m}K^{d-r/m},\qquad
r/m-d\ge \frac{d(d+1)}{2m}.
$$
The last inequality follows by expanding $t_K-t_m$. The first half of $S_m$ is at most $\sqrt K(1+\log K)$. Summing a geometric series for the second half gives the bound $2K/m+2K/\log K$ on its contribution. Thus $S_m=O(K/\log K)$ when $m\ge K/2$ and $S_m=O(K)$ throughout.

For $m<K/2$, the exponent $d-r/m$ is at most $-K/4$, so the total contribution to normalized probability is $\exp(-\Omega(K\log K))$. For $m\ge K/2$ and $d\ge L_0 K/\log K$ the negative contribution to the logarithm is at least $L_0^2 K/(2\log K)$; for large enough $L_0$ the total probability is $\exp(-\Omega(K/\log K))$. This controls $\mathbb E(K-M)$. Also
$$
\mathbb E[2^J{\boldsymbol 1}_{M\ge K/2}]
 \le 2K^2\exp(O(K/\log K)).
$$
Taking $J\ge L_1 K/\log K$ in Markov's inequality gives the corresponding upper tail for $J$ for large $L_1$. Since $J\le n$, the rare region $M<K/2$ has negligible expectation contribution. This proves Theorem 2.

Finally, the unnormalized upper bound at $w=1$, summed over all $m$, gives $Z\le e^{O(K/\log K)}/K!$. Combining this with the single-term lower bound proves Theorem 3 by Stirling's formula and $K=\sqrt{2n}+O(1)$. $\square$

## References and verification scope

1. M. Riedel, [Nested Cycle Partitions](https://combinatorialsums.risc.jku.at/papers/ncp-comp2.pdf), 2026.
2. M. Riedel, [A class of cycle type restricted permutation: distinct lengths](https://combinatorialsums.risc.jku.at/papers/dcs-statA.pdf), 2026.
3. M. Riedel, [A class of cycle type restricted permutation: total cycles](https://combinatorialsums.risc.jku.at/papers/dcs-statB.pdf), 2026.
4. P. Flajolet, É. Fusy, X. Gourdon, D. Panario and N. Pouyanne, [A Hybrid of Darboux's Method and Singularity Analysis in Combinatorial Asymptotics](https://arxiv.org/abs/math/0606370), 2006, Proposition 1.

The proofs above do not use finite verification. The Python replay compares an exact permutation census with the marked generating functions and checks the nested counting recurrence. The included Lean source covers supporting arithmetic and small exact examples only; this is not a full formalization of the asymptotic theorems. No external referee or priority claim is made.
