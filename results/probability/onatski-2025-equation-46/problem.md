# Second-order asymptotics for a Gaussian partial circulant

Alexei Onatski, *Precise asymptotics for the norm of large random rectangular Toeplitz matrices*, [Section 6, equation (46), page 21](https://arxiv.org/abs/2509.04349v1). See also (8), (43)–(45) and Lemma 21.

Let $a_0,\dots,a_{n-1}$ be independent standard real Gaussian variables. Set $C_{ij}=a_{(j-i)\bmod n}$ for $0\le i<p$ and $0\le j<n$. Use the operator norm for Euclidean spaces. Lemma 21 assumes even $n$ and a fixed ratio $p/n=c\in(0,1]$.

With natural logarithms, put

$$
\theta_c=-2\sum_{j=1}^\infty \log\!\left(1-\left(\frac{\sin(\pi cj)}{\pi cj}\right)^2\right).
$$

Does $\|C\|^2/p-\log(n/2)$ converge in distribution to the law with cumulative distribution function $\exp(-\exp(-(x-\theta_c)))$?
