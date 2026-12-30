# ALGEBRA-44: Problem 9.8

## Uniform integer parameters and the minimal resolution for four generators

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Four generators give a compact description of a numerical semigroup, but the relations between them can vary widely. Integer parameters describe which choices are nearly Gorenstein. The construction then gives the matrices in a minimal free resolution and explains how redundant terms are removed.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1801.00153) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Dumitru I. Stamate, *Betti numbers for numerical semigroup rings* (2018), [arXiv:1801.00153](https://arxiv.org/abs/1801.00153). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Find a parametrization of the 4-generated nearly Gorenstein semigroups and describe the minimal resolution of their semigroup ring.

## Earlier result

Parametrisation of the new part (4-generated nearly Gorenstein, not almost symmetric) given by five explicit families, each proved to consist of 4-generated nearly Gorenstein non-almost-symmetric semigroups with computed defining ideal, Apéry set, pseudo-Frobenius numbers and type: F1 (type 2, Betti (1,4,5,2), ideal = a binomial plus the 2x2 minors of a 2x3 matrix, explicit resolution; nearly Gorenstein exactly under stated exponent conditions), F2 (type 2, Betti (1,5,6,2)), T and U (type 3, Betti (1,6,8,3)), and V = L with F(L) added for a 3-generated symmetric L (type 3). Round 2 (not yet independently checked): for every 3-generated symmetric L, H = L with F(L) added has 6 minimal relations and Betti numbers (1,6,8,3); explicit resolution maps for F2, T and U, verified symbolically for all parameters with exactness by the Buchsbaum-Eisenbud criterion; for any number of generators a nearly Gorenstein non-almost-symmetric H has F - f = n_i - n_j for some pseudo-Frobenius f != F; structure and a criterion in type 2. Computed, not proved: every 4-generated nearly Gorenstein non-almost-symmetric semigroup with largest generator <= 200 (87,782 of 40,256,202) lies in these families. Open: the converse in general (type 2 case analysis and type 3), the type bound t <= 3 as used, and resolution maps for V.

## Earlier verification

Run from this folder:

```bash
read answer.md and answer_r2.md; ./replay.sh; sh r2/replay_r2.sh (about 10 minutes)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
