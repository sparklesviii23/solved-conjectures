# OV47-122: Question 47.122

**Status: DISPROVED**

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let M be an LCK manifold that has a 1-dimensional transver- sally Kähler holomorphic foliation. Is it necessarily Vaisman?

## Result

Negative as stated (paper.pdf): the Inoue surface S^0 = (H x C)/Gamma is LCK (Tricerri), not Vaisman (it has no compact curves, while compact Vaisman manifolds contain elliptic curves), and the vertical foliation {w = const} is a smooth 1-dimensional holomorphic foliation that is transversally Kaehler with the Gamma-invariant transversal form i dw^dwbar/(Im w)^2 (invariance checked in code/check.py). LCK OT manifolds of type (s,1) give further examples; the book itself (Ch. 22) notes their canonical foliation is transversally Kaehler. The question probably intended a stronger hypothesis (e.g. transversal form tied to the Lee form, or compact leaves); those variants remain open.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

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
