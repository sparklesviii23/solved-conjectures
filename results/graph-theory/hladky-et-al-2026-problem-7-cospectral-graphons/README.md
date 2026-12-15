# 229 · Hladký et al., Problem 7 - Finite cospectral approximations of graphons with equal edge density

**Status: Proved**

Two cospectral graphons have paired finite cospectral approximations if and only if their edge densities are equal. Thus the counterexample asked for in Problem 7 does not exist.

First, rational step functions match a finite list of large eigenvalues. Small additional blocks then balance the remaining spectra and the edge densities. The final construction replaces each edge weight with a bipartite graph. Its extra eigenvalues depend in total only on the sum of the weights and the sum of their squares. Both sums agree.

The result gives convergence in cut distance. The finite graphs in the construction can be very large.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The checks include two 80-vertex graphs with different degree lists and the same spectrum.
