# Bašić et al., Open Problem 13

Bojan Bašić, Alfie Davies, Aleksa Džuklevski, Strahinja Gvozdić and Yannick Mogge,
[Seeing is not believing in limited visibility cops and robbers](https://arxiv.org/abs/2507.00941v1), 2025.
See Definitions 9 and 10, Figure 3 and Open Problem 13, page 15.

## Equality of the sight and inference numbers

Fix an integer $\ell\ge1$ and a finite simple graph $G$.
A cleaner sees the closed ball of radius $\ell$ about its vertex.
Place a team of cleaners anywhere, allowing repetitions.
Gas initially occupies all unseen vertices.
Each cleaner may move one edge or stay in place.
Remove gas from all newly visible balls.
Gas then spreads one step from each remaining gaseous vertex to unseen neighbors.

Let $c^{\rm see}_\ell(G)$ be the minimum team size that can remove all gas.
Let $\iota^1_\ell(G)$ be the minimum team size that can leave at most one gaseous vertex at any stage, including immediately before the spread.

Which graphs satisfy $c^{\rm see}_\ell(G)=\iota^1_\ell(G)$?

The paper changes the use of a prime in the notation for sight and capture.
The definition here follows the cleaning interpretation in Section 3.
The goal is to see the robber.
