# OV47-129: Question 47.129

## A logarithmic foliation which is not taut

**Pomirleanu Vlad-Andrei** · **Proposed counterexample**

A logarithmic foliation on a Hopf surface provides a concrete test for two proposed geometric properties. Its behavior around the quotient obstructs both a transverse Kähler structure and tautness under the stated assumptions.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2208.07188) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let M be a Vaisman manifold of LCK rank 1, M = M̃ /⟨Z⟩, and Σ the canonical foliation. Assume that the generator of the Z-action on M̃ has a logarithm (this is not given, see Example 14.8), and let Ξ be the corresponding logarithmic foliation. Suppose that Ξ ̸= Σ. Will Ξ always admit a transversally Kähler structure? Is Ξ always taut?

## Earlier result

First question answered negatively (paper.pdf): on the diagonal Hopf surface (C^2 minus 0)/<diag(l1,l2)> with log l1/log l2 not real (Vaisman of LCK rank 1), the logarithmic foliation of log A = diag(log l1, log l2) differs from Sigma and is not transversally Kaehler: off the axes its leaf space is the torus C/2 pi i (aZ + bZ) via w = b log z1 - a log z2, and near an axis any transversal form is O(|z1|^2) in w while every torus point has representatives with z1 -> 0, forcing it to vanish. Checks in code/check.py. Second question (is Xi always taut?) not treated.

## Earlier files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Earlier verification

Run from this folder:

```bash
python3 code/check.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
