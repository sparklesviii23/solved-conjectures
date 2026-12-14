# 134 · Li–Wang–Guo, Conjecture 1 - Signless Laplacian spectral radius with a fixed induced subgraph

**Status: Proved**

Let $H$ be a nonempty induced subgraph of a finite simple graph $G$. Set $t=|E(G)|-|E(H)|$. For some vertex $v$ of $H$, attaching $t$ leaves at $v$ gives a graph with signless Laplacian spectral radius at least that of $G$.

The proof puts weights on edges and sums the weights at their endpoints. Each edge outside the induced subgraph can meet it at only one vertex. A star makes all the outside edges meet at a vertex with largest internal sum.

- [Conjecture and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Integer checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks compare the incidence norms on all labeled graphs through five vertices for selected edge weights. The proof covers all real weights and graph sizes.
