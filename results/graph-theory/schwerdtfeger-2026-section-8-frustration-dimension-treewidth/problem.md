# Schwerdtfeger - Does algebraic frustration dimension bound treewidth?

For a connected graph with a cycle, choose an unbalanced signing $\sigma$, nonnegative vertex weights $s_v$ and nonnegative edge lengths $\ell_{uv}$. Maximize

$$\sum_v s_v\|y_v\|^2$$

over vectors in a common finite-dimensional real Euclidean space with $\|y_u-\sigma_{uv}y_v\|\le\ell_{uv}$ on every edge. A signing is unbalanced if some cycle has negative sign product.

For each choice of data, take the minimum rank of an optimal embedding. Let $d(G)$ be the maximum of these minima. Set $d(G)=1$ on a tree with at least two vertices and $d(G)=0$ on an isolated vertex. For a disconnected graph take the largest component value.

Does a function on the nonnegative integers bound the treewidth of each finite simple graph $G$ in terms of $d(G)$?

Source V2762. Uwe Schwerdtfeger, [The algebraic frustration dimension of a graph](https://doi.org/10.37236/12461), Definition 3 on page 5 and Section 8 on page 23.
