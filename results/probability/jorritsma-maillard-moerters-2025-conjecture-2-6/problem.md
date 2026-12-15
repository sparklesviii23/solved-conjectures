# Barely supercritical phase in the gamma-growing random graph

Joost Jorritsma, Pascal Maillard and Peter Mörters, *The critical percolation window in growing random graphs*, [Definition 2.1 and Conjecture 2.6, page 5](https://arxiv.org/abs/2512.18937v1).

For fixed $0\le\gamma<1/2$ take vertices $1,\ldots,n$. Each pair $i<j$ is an edge independently with probability $\min(1,\beta_n i^{-\gamma}j^{\gamma-1})$. Let $L_n$ denote the number of vertices in a largest connected component.

Write $\beta_c=1/4-\gamma/2$. Suppose $\beta_n\to\beta_c$ with $\liminf_n 4\beta_c(\beta_n-\beta_c)(\log n)^2>\pi^2$. Is there one constant $c(\gamma)>0$ for all such sequences such that

$$
\frac{L_n}{n\exp(-\pi/(2\sqrt{4\beta_c(\beta_n-\beta_c)}))}\ \longrightarrow\ c(\gamma)
$$

in probability?
