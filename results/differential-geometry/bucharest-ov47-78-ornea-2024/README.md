# OV47-78: Question 47.78

**Status: PROVED**

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let M be a Vaisman manifold equipped with a non-degenerate Poisson structure. Can M be irregular?

## Result

Answered positively (paper.pdf). The diagonal Hopf surface H = (C^2 minus 0)/<diag(2,3)> is Vaisman (diagonal Hopf surfaces admit Vaisman metrics, Ornea-Verbitsky Ch. 25, Belgun) and irregular (a diagonal Hopf surface H_{alpha,beta} is quasi-regular iff alpha^m = beta^n for some m,n >= 1, as stated in the book; 2^m = 3^n has no solution). The bivector z1 z2 d/dz1 ^ d/dz2 is invariant under diag(alpha,beta) (both z1 z2 and d/dz1 ^ d/dz2 scale by alpha beta), hence descends; on a surface every holomorphic bivector is Poisson; it has maximal rank 2 on the dense set z1 z2 != 0. So a Vaisman manifold with a non-degenerate holomorphic Poisson structure can be irregular. Same construction with log-canonical bivectors on generic diagonal Hopf manifolds of dimension 2n.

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
