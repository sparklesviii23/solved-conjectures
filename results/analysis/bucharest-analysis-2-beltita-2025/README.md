# ANALYSIS-2: Problem 7.1

## Homeomorphic nilpotent duals with non-Morita-equivalent group algebras

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Two ten-dimensional nilpotent Lie groups have spaces of irreducible representations with the same topology. Their operator algebras still differ in how the pieces fit together at the characters. An invariant of this attachment distinguishes the algebras even up to strong Morita equivalence.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2508.08904) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Ingrid Beltiţă, Daniel Beltiţă, *Strong C*-rigidity of the Heisenberg groups* (2025), [arXiv:2508.08904](https://arxiv.org/abs/2508.08904). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Problem 7.1. Do there exist nilpotent Lie groups G1 and G2 with G c1 ≃ G c2 , for which C ∗ (G1 ) and C ∗ (G2 ) fail to be Morita equivalent/∗-isomorphic?

## Earlier result

For 1-connected nilpotent Lie groups (the source's setting) not settled; partial results. If groups need not be connected, the *-isomorphism version is yes: Z/5 and D8 both have a discrete 5-point dual, but C*(Z/5) = C^5 is not *-isomorphic to C*(D8) = C^4 + M_2(C) (for compact groups Morita classes depend only on the size of the dual, so the Morita version needs non-compact groups). Proved: homeomorphic duals force equal index, hence equal dimension parity and equal K-theory (Connes-Thom), so K-theory alone cannot separate such groups; for Metivier groups the dual depends only on (dim centre, dim g/z), giving an uncountable family of pairwise non-isomorphic 10-dimensional groups n_a with homeomorphic duals (simpler than the source's Example 5.7); every homeomorphism of these duals preserves the characters; for n_a and for Example 5.7 the canonical extensions have the same quotient, the same K-theory six-term sequences and the same KK^1 classes along each connected family, and trivial Dixmier-Douady classes. Open: these extensions are not full, so absorption theorems do not decide Morita equivalence or isomorphism.

## Earlier verification

Run from this folder:

```bash
read answer.md; python -I checks.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
