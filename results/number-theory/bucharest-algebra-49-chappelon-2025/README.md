# ALGEBRA-49: Problem 4.6

## Leaf density in the numerical semigroup tree

**Pomirleanu Vlad-Andrei** · **Result from the literature**

Each branch of the numerical semigroup tree records a permissible deletion. A leaf is a semigroup from which no such deletion is possible. Applying O’Dorney’s counting theorem shows that the fraction of leaves approaches about 38.2 percent as the number of gaps grows.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2507.15006) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Jonathan Chappelon, Jorge L. Ramírez Alfonsín, Dumitru I. Stamate, *Numerical semigroup tree: type-representation* (2025), [arXiv:2507.15006](https://arxiv.org/abs/2507.15006). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Investigate the asymptotic behavior of ℓ(g)/n(g). More precisely, is it true that lim_{g→∞} ℓ(g)/n(g) exists? More ambitious, is it strictly less than 1/2 ?

## Earlier result

Computed ℓ(g)/n(g) for all g ≤ 47: it increases from 0.3768 (g = 30) to 0.3806 (g = 47) with decreasing increments, consistent with a limit below 1/2. Evidence only, no proof.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
cd code && python3 -I agg.py 47 8
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
