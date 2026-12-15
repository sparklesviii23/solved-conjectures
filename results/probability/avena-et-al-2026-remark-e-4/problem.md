# Infinite-speed mixing from a stationary degree-two configuration

Luca Avena, Remco van der Hofstad, Frank den Hollander and Oliver Nagy, *Mixing of fast random walks on dynamic random permutations*, [Remark E.4, page 828](https://doi.org/10.1007/s00440-025-01375-8). See Definitions 1.6, E.1 and E.2 and the fixed-start convention of Theorem E.3.

Each of $n$ labeled vertices has two half-edges. Initially match all half-edges uniformly. Allow loops and parallel edges. At each step select two distinct edges uniformly and replace them by one of the two other pairings of their four half-edges, with equal probabilities.

Start the walk uniformly on the initial component of a specified vertex. After every rewiring, replace the mass at each vertex by the average mass over its new connected component. Let $\tau_n(\varepsilon)$ be the first time the resulting distribution is within total variation distance $\varepsilon$ of uniform on the vertices.

For every fixed $0<\varepsilon<1$, does $\tau_n(\varepsilon)/n$ tend to zero in probability over the matching and rewiring process?
