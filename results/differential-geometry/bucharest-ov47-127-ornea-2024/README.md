# OV47-127: Question 47.127

## Transverse Kähler forms obstruct non-Vaisman type

**Pomirleanu Vlad-Andrei** · **Proposed proof**

A transverse Kähler form would supply positive geometry in the directions across the foliation. Restricting such a form to a carefully chosen Hopf surface gives an obstruction. The argument explains how this detects failure of Vaisman type.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2208.07188) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Can a logarithmic foliation on a non-Vaisman LCK manifold with potential admit a transversally Kähler structure? We expect that the answer is negative.

## Earlier result

Expected negative answer confirmed for the basic non-Vaisman example (paper.pdf): on the non-diagonal Hopf surface (C^2 minus 0)/<A>, A = [[lambda,1],[0,lambda]], every closed semi-positive (1,1)-form vanishing on the logarithmic foliation (orbits of A^t = exp(t log A)) is zero, so the foliation is not transversally Kaehler. Proof: off the compact leaf E = {z2=0} the leaf space is the cylinder C/PZ with coordinate u = z1/z2 - log z2/(lambda log lambda); near E a transversal form must behave like |z2|^4 in u, and periodicity of u forces h = 0. Invariance of u and du/dz2 checked in code/check.py. Higher dimensions and general LCK manifolds with potential not treated.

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
