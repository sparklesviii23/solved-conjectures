# Baran, Hermon, Šarković, Sly and Sousi, §1, p. 2 - Logarithmic cutoff in the small-world network model

Let $d\ge 3$ and $0\le r<d$ be fixed. Start with the graph of nearest neighbors on $(\mathbb Z/n\mathbb Z)^d$. Let $|x-y|$ be distance in that graph. For every unordered pair of distinct vertices, independently add one edge with probability

$$
p_{xy}=Z_n |x-y|^{-r},\qquad \sum_{y\ne x}p_{xy}=1.
$$

Keep both edges if a nearest-neighbor pair receives an added edge. At each integer time, the walk chooses one incident edge uniformly. Let $P$ be its transition matrix. The stationary mass $\pi(x)$ is proportional to the degree of $x$.

For a fixed realized graph let

$$
t_n(\delta)=\min\left\{t:\max_x\|P^t(x,\cdot)-\pi\|_{\mathrm{TV}}\le\delta\right\}.
$$

Is $t_n(\delta)$ of order $\log n$ with high probability, and does $t_n(\delta)/t_n(1-\delta)$ converge to one in probability for every fixed $0<\delta<1/2$?

## Source

Zsuzsanna Baran, Jonathan Hermon, Anđela Šarković, Allan Sly and Perla Sousi, [Random walk on the small-world network model in 3 or more dimensions](https://arxiv.org/abs/2609.12056v1), 2026. See Definition 1.1 on page 1 and the unnumbered conjecture on page 2. The paper's main theorem treats the separate critical case $r=d$.
