# 138 · Barranca, Conjecture 2.1.2 - Induced subgraphs determined by the adjacency spectrum

**Status: Proved**

For nonempty finite simple graphs, the list consists of one vertex, an edge, two isolated vertices, a triangle and the three-vertex path. For each other graph $H$, two graphs with the same adjacency spectrum differ on whether they contain an induced copy of $H$.

The proof uses Godsil–McKay switching on sets of four vertices. Several switches at once can reduce the maximum degree below the degree required by $H$. A separate count handles minimum degree two.

**This is a computer-assisted proof.** The finite part is essential. Run **sh verify.sh** with Python 3.10 or later. No third-party package is required. The program checks 20 pairs by integer traces. It also checks all 7,015 remaining ordered degree realizations on six through ten vertices after the reductions in the proof.

- [Conjecture and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact finite certificate](verify.py) and [recorded output](verification.txt)
