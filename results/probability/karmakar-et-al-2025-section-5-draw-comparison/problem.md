# Comparison of draw probabilities at threshold three

Sayar Karmakar, Moumanti Podder, Souvik Roy and Soumyarup Sadhukhan, *Percolation games on rooted, edge-weighted random trees*, [Section 5, second unnumbered conjecture, page 17](https://arxiv.org/abs/2406.00831v2). Sections 3 and 4 specify the rules and recursion.

A Galton–Watson tree has offspring law $\chi$ on the nonnegative integers with $\chi(0)<1$. Each edge independently has weight $-1,0,1$ with probabilities $p_{-1},p_0,p_1$. Both players see the whole tree and its weights.

The token starts at the root. The players take turns moving it to a child. The mover adds the edge weight to their capital. Reaching 3 wins and reaching 0 loses. A player with no move loses. Infinite play is a draw. Both players prefer a win to a draw and a draw to a loss.

Let $d_{i,j}$ be the probability of a draw under optimal play from capitals $i,j$, with the first player moving first. Must $d_{1,2}\ge d_{2,1}$ hold for every such $\chi$ and every probability vector?
