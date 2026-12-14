# Conjecture 3 on the double-sided information bottleneck

Let $X$ be a fair bit and $Y=X\oplus N$, with independent Bernoulli noise of parameter $p\in[0,1/2]$. Over finite Markov chains $U-X-Y-V$, maximize $I(U;V)$ subject to $I(X;U)\le c$ and $I(Y;V)\le d$ in bits.

For each $0<c,d<1$, does a threshold $\theta(c,d)<1/2$ exist such that for every $p>\theta(c,d)$ the maximum is

$$
1-h_2(\alpha*p*\beta),\qquad \alpha=h_2^{-1}(1-c),\quad\beta=h_2^{-1}(1-d)?
$$

Here $h_2$ is binary entropy in bits, the inverse takes values in $[0,1/2]$, and $x*y=x(1-y)+(1-x)y$.

Michael Dikshtein, Or Ordentlich and Shlomo Shamai (Shitz), [*The Double-Sided Information Bottleneck Function*](https://doi.org/10.3390/e24091321), Entropy 24 (2022), 1321, Section 3.1, Conjecture 3.
