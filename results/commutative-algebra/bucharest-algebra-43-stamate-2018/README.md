# ALGEBRA-43: Question 3.7

## Unbounded type and simultaneous Betti growth with eight generators

**Pomirleanu Vlad-Andrei** · **Proposed counterexample**

Fixing the number of generators of a numerical semigroup ring might appear to bound the complexity of its relations. A family with eight generators makes the type and all positive Betti numbers grow together. The same examples apply to both classes in the question.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1801.00153) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Dumitru I. Stamate, *Betti numbers for numerical semigroup rings* (2018), [arXiv:1801.00153](https://arxiv.org/abs/1801.00153). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Is there any bound for the type and the rest of the Betti numbers for K[H] in terms of emb dim(H) when K[H] is almost/nearly Gorenstein?

## Earlier result

No bound and no unbounded family are proved yet. Proved: a semigroup criterion for nearly Gorenstein (H is nearly Gorenstein iff every minimal generator n has a pseudo-Frobenius number f with n + f - f' in H for all pseudo-Frobenius f'); almost symmetric implies nearly Gorenstein; and the family H_k = <m, m+1, m+3, ..., m+2k-1, m+2k>, m = 4k+2, is almost symmetric with embedding dimension e = k+2 and type 2e-5, so any bound t <= f(e) must have f(e) >= 2e-5 (and the last Betti number is at least 2e-5). Computed (no proof): almost symmetric families with type 14 at e = 6 and type 4e-10 for e = 3L, L <= 8; an exhaustive run over all numerical semigroups of genus <= 38 gives the same maximal type for nearly Gorenstein and almost symmetric (3, 5, 7, 10, 11 for e = 4..8), consistent with a bound.

## Earlier verification

Run from this folder:

```bash
read answer.md; see its replay section (ns.c, tree.c, verify_family.py, verify_L.py)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
