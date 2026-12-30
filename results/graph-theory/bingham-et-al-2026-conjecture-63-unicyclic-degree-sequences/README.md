# 278 · Bingham et al., Conjecture 63 - Degree sequences from the chromatic symmetric function for cycles of length at least four

**Status: Partially proved**

The proof is complete for cycle lengths of at least four.

[Problem and source](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Checks](verify.py)

For connected unicyclic graphs with cycle length at least four, equal chromatic symmetric functions imply equal degree sequences. The numbers of internal edges and nontrivial attached trees also agree. The proof uses the chromatic polynomials after one or two vertices are removed.

For a triangle and odd total order, both counts and the three attached tree sizes are determined. The degree sequence also follows if one tree size is coprime to both others. A possible difference in the remaining case has an explicit form. This entry leaves that case open.

Run **sh verify.sh** with Python 3 to check the identities on small graphs and the recovery of the tree sizes. External review is pending.
