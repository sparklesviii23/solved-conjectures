# 283 · Soberón and Takahashi, Conjecture 6.5 - Four planar measures that three parallel lines cannot bisect

**Status: Disproved**

[Problem and sources](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact checks](verify.py)

Four smooth, strictly positive probability densities in the plane give a counterexample to the parallel-hyperplane bisection conjecture. This is also the question listed as Sadovek, Conjecture 2.4.

Two of the densities are small perturbations of a radial Gaussian. Their half-plane integrals give two power sums. For three distinct cuts, these sums are incompatible. For two cuts, they force a centered strip. The other two measures give that strip different masses.

The construction extends to every even dimension when $k$ is 0 or 3 modulo 4. The proof also gives compactly supported examples.

Run **sh verify.sh** with Python 3 to check the polynomial identities and finite instances of the coefficient construction. The proof treats every direction and every offset. External review is pending.
