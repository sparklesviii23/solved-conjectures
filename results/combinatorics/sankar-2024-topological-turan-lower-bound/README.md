# Sankar, Conjecture 6.2: Topological Turán lower bound for 2-complexes

**Status: Proved.** [Original conjecture](https://arxiv.org/html/2408.09029v2#S6.SS2) in Maya Sankar’s *An Improved Turán Exponent for 2-Complexes*.

For each fixed finite two-dimensional simplicial complex $X$ in which each edge belongs to at least two triangles, $\operatorname{ex}_{\mathrm{hom}}(n,X)=\Omega_X(n^{5/2})$.

The [proof](PROOF.md) finds a subcomplex that occurs in every triangulation of $X$. It cuts that subcomplex along its singular graph to count triangulations, then uses random deletion to construct the required hypergraphs.

The result is a lower bound. It does not settle the matching upper-bound conjecture. The proof uses Gao’s theorem for closed surfaces. It requires no computation and has not been formalized in Lean or externally refereed.

Maintainer: sparklesviii.
