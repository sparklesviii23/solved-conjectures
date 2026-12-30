# 235 · Krishnan and Li, Conjecture 43 - Internally disjoint paths in connected friends-and-strangers graphs with a star

**Status: Proved**

In a connected friends-and-strangers graph $\mathrm{FS}(X,\mathrm{Star}_n)$, the maximum number of internally vertex-disjoint paths between two distinct configurations is the smaller of their degrees.

Fix one position of the star center. Contract each component that avoids this position. The resulting bipartite graph has enough connectivity to join the surviving configurations with the center at that position. Paths from the other endpoint reach this set through different first swaps.

Run `sh verify.sh` here for exact checks on small graphs. The script tests adjacent and nonadjacent pairs by vertex capacities.

[Question and source](problem.md) · [Written proof](paper.pdf) · [LaTeX](paper.tex) · [Check](verify.py) · [Output](verification.txt)
