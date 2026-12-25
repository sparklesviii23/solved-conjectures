**Earlier working note. The current report supersedes this material.**

# 399 — An exponential lower bound on the stable type counts


Conjecture 4.2 asks if the genus-$g$ counts $n(g,t)$ are unimodal in $1\le t\le g$ for every $g$. The archive checks $g\le47$. The following lower bound improves the quadratic growth estimate from the source's Theorem 3.10, but does not compare all adjacent counts.

For $d\ge23,\ g\ge3d-1$,
\[
 n(g,g-d)\ \ge\ (1-8(3/4)^{12})\,2^{d-23}.
\]
Take binary words of length $N=d+1$ with first twelve positions zero, last twelve one and all other entries independent fair bits. Call $k$ attained if a 0 occurs $k$ places before a 1. Every $1\le k\le12$ is attained since, in each residue class modulo $k$, the word starts with 0 and ends with 1. Every $k$ with $N-k\le23$ and $k\ge12$ is attained since the distances from the initial twelve positions to the final twelve fill $[N-23,N-1]$.

For $k>12,\ N-k\ge24$ the edges of length $k$ split into disjoint paths. Alternate edges on each path to select at least $\lfloor(N-k)/2\rfloor$ disjoint pairs. A forced initial bit can only be on the left of such a pair and a forced final bit only on its right. Thus the independent events of seeing 01 each have probability at least $1/4$. The union bound for any failure is at most $\sum_{u\ge24}(3/4)^{\lfloor u/2\rfloor}=8(3/4)^{12}<1$. There are $2^{N-24}$ words in the experiment.

Pad each successful word on the left with ones and on the right with zeros to obtain exactly $d$ zeros and $d$ ones. This creates no new distances, and stripping the initial ones and trailing zeros recovers the word. Propositions 3.3 and Theorem 3.7 in the source identify these balanced vectors with distinct semigroups of genus $g$ and type $g-d$. The count follows.

The failed comparison is that other balanced words may have longer unpadded cores with missing distances. The bound controls a subset, without any upper estimate on those other contributions at $d-1$.

Source: [ALGEBRA-46](https://arxiv.org/abs/2507.15006). The prior comparison uses the archived write-up and the ledger.
