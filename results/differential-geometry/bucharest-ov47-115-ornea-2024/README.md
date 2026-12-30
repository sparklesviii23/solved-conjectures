# OV47-115: Question 47.115

**Status: DISPROVED**

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> A holomorphic bundle B on a Hopf surface is called filtrable if B admits a filtration by coherent sheaves, with successive subquotients coherent sheaves of rank ⩽ 1, and extensible if the pullback of B to C2 \0 can be extended to a coherent sheaf on C2 . Is filtrability equivalent to extensibility for any vector bundle? For diagonal Hopf manifolds of dimension > 2, filtrability follows from [Ve8], and extensibility from Siu theorem (Theorem 27.5), see also Theorem 27.3.

## Result

Answered negatively (paper.pdf): filtrability does not imply extensibility on Hopf surfaces. Lemma: if the pullback of B to C^2 minus 0 extends to a coherent sheaf on C^2, its reflexive hull is locally free (smooth surface), hence trivial (Oka-Grauert), so B is given by an automorphy factor M(z) that extends with invertible M(0); deforming M(tz), gamma_t(z) = gamma(tz)/t to t = 0 gives a flat bundle of the same topological type, so c2(B) = 0 in H^4 = Z (flat bundles have torsion Chern classes). Ballico-Gasparim, arXiv:2602.06936, Theorem 3.19: stable filtrable bundles with trivial determinant and any c2 = c > 0 exist on classical Hopf surfaces; these are filtrable but not extensible. The converse direction (extensible => filtrable) is not settled here.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.

## Replay

Run from this folder:

```bash
none (proof in paper.pdf)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
