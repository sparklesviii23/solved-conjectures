# Cleaning a connected graph with two radius-one cleaners

Two cleaners start at chosen vertices. Each sees its vertex and its neighbors. All other vertices initially contain gas. Each cleaner can stay or move to a neighboring vertex. After the move, all vertices in sight become clean. Remaining gas then spreads one step outside the visible set.

Can the cleaners make at least $\min(10,|V(G)|)$ vertices clean at the same time on every connected graph $G$? The count may be taken immediately after a move, before the next spread. This is the convention in Figure 3 and Propositions 14 to 16 of the source.

Bojan Bašić, Alfie Davies, Aleksa Džuklevski, Strahinja Gvozdić and Yannick Mogge, [*Seeing is not believing in limited visibility cops and robbers*](https://arxiv.org/abs/2507.00941v1), 2025, Section 3, Conjecture 18, page 22.
