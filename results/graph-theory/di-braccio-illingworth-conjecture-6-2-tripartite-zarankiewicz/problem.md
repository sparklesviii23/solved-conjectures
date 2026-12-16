# The Zarankiewicz problem on tripartite graphs

**Source.** Francesco Di Braccio and Freddie Illingworth, [The Zarankiewicz problem on tripartite graphs](https://doi.org/10.1112/jlms.70621), Section 6. The supplied catalogue labels the question Conjecture 6.2. In [version 1](https://arxiv.org/abs/2412.03505v1) the conjecture appears in the paragraph after Problem 6.1 on page 19. Problem 6.2 in that version asks a different question about more than three parts.

## Question

Fix integers $1\le t\le s\le r$. Does a constant $K=K(t,s,r)>0$ exist such that the following holds for every positive integer $n$?

Let $G$ be a simple tripartite graph with three parts of size $n$. If $\delta(G)\ge n+K n^{1-1/t}$, then $G$ contains a complete tripartite subgraph with parts of sizes $t,s,r$. The sizes can occur in any order.

## Scope of the proof

The sufficient minimum degree in this note is $n+K n^\alpha$.

- For $t\ge2$, take $\alpha=\max\{1-1/t,\ 1-2/s+2/s^2\}$.
- For $t=1<s$, take $\alpha=\max\{1/3,\ (s-1)/(2s)\}$.
- For $t=s=1$, take $\alpha=0$ and $K=r$.

For $t\ge2$ the two choices of a common neighbourhood give the proposed exponent through $s=2t-2$. At $s=2t-1$ the second estimate first loses a power of $n$. This leaves a gap for $s\ge2t-1$ when $t\ge2$, and for $s\ge2$ when $t=1$.
