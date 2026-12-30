# ALGEBRA-46: Conjecture 4.2

## Localizing the peak and counting stable types

**Pomirleanu Vlad-Andrei** · **Partial result**

Numerical semigroups with the same number of missing integers can be grouped by the kinds of gaps they have. Do the group sizes rise to a single peak and then fall? An asymptotic estimate establishes the direction of change along part of each sufficiently large row and narrows the possible location of the peak. The full single-peak assertion remains open.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2507.15006) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Jonathan Chappelon, Jorge L. Ramírez Alfonsín, Dumitru I. Stamate, *Numerical semigroup tree: type-representation* (2025), [arXiv:2507.15006](https://arxiv.org/abs/2507.15006). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let 1 ⩽ t ⩽ g be integers. Then, the sequence n(g, 1), n(g, 2), . . . , n(g, g) is unimodal.

## Earlier result

Unimodality of n(g,1),…,n(g,g) verified for all g ≤ 47 (the source checked g ≤ 33), by an enumeration of about 6·10^10 numerical semigroups. No proof.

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
