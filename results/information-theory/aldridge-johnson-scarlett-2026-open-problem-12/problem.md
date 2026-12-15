# Aldridge, Johnson and Scarlett, Open Problem 12

Fix $0<\theta<1$ and $0<\rho<1/2$. Let $S$ be a uniform subset of $[n]$ of known size $k=\lfloor n^\theta\rfloor$. A test on a pool $A$ returns the bit indicating whether $S$ meets $A$, independently flipped with probability $\rho$.

The pool can depend on all earlier answers. There is no limit on the number of stages or the decoding computation. A strategy may use at most $T_n$ tests on any history. Require the error probability for recovering the full set $S$ to tend to zero.

Determine the supremum of $\liminf_{n\to\infty}\log_2\binom nk/T_n$ over such strategies.

This is the symmetric noise case of Matthew Aldridge, Oliver Johnson and Jonathan Scarlett, [Group Testing: An Information Theory Perspective, second edition](https://arxiv.org/abs/1902.06002v4), Section 5.2.2 and Open Problem 12 on page 157.
