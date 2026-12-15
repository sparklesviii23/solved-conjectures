# 300 · Cambie et al., Conjecture 36 - Independent set deletion in k-connected graphs of treewidth k

**Status: Disproved**

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Check](verify.py)

Can an independent set be deleted from each $k$-connected graph of treewidth $k$ so that the remaining graph is $(k-1)$-connected and has treewidth at most $k-1$?

For every $k\ge3$, a counterexample has $(k+1)^2$ vertices. Start with a clique of order $k+1$ and attach a complete bipartite graph at each vertex. After any independent deletion, a vertex has degree at most $k-2$ or a clique minor of order $k+1$ remains.

The cases $k=1$ and $k=2$ are affirmative, as explained in the source.

Run `sh verify.sh` here with Python 3. It checks the decompositions, connectivity and all 62,874 independent sets in the examples for $k=3,4$. The proof covers all $k\ge3$. Independent review is pending.
