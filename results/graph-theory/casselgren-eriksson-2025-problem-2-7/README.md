# 196 · Casselgren and Eriksson, Problem 2.7 - Unbounded gap between adaptable and separation choosability

**Status: Proved**

For every prime q, a finite graph has separation choosability $q+2$ and adaptable choosability at least $2q+2$. Thus the difference can exceed any fixed bound.

The graph has a central clique and many other cliques. Each central vertex is adjacent to every other vertex. For separation lists, a count of shared colors lets each remaining clique use distinct colors. For adaptable lists, one clique is left with more vertices than available points of an affine plane.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite incidence and list checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.
