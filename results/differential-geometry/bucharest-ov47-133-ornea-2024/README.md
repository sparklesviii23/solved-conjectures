# OV47-133: Question 47.133

**Status: DISPROVED**

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let M be a complex, not necessarily complete affine mani- fold admitting an LCK structure. The examples include Vaisman nilmanifolds of Heisenberg type, Hopf manifolds and OT manifolds. In all these cases, the mon- odromy of the flat connection is abelian. Let M be a complex, not necessarily complete, affine manifold admitting an LCK structure. Is its monodromy abelian? In conclusion, there is no conclusion. Things go on as they always have, getting weirder all the time. The Principia Discordia, 4th edition. Math is hard, let’s go shopping. attributed to Teen Talk Barbie, by Mattel Inc. (1992) – 706 –                              version 6.0, December 5, 2024

## Result

Answered negatively (paper.pdf): the monodromy need not be abelian. A secondary Kodaira surface M = C^2/Gamma is a complete affine complex surface (Kodaira: Gamma acts by affine maps, containing the Heisenberg shears t(z,w) = (z+alpha, w + conj(alpha) z + beta) and an element g with linear part [[zeta,0],[c,1]], zeta != 1 a root of unity, because the base of the elliptic fibration is CP^1; normality of the primary subgroup forces the (2,2) entry to be |zeta|^2 = 1). M is Vaisman by Belgun's theorem (non-Kaehler elliptic surfaces are Vaisman; Ornea-Verbitsky Prop. 25.46). The linear parts [[zeta,0],[c,1]] and [[1,0],[conj(alpha),1]] do not commute for alpha != 0, zeta != 1, so the linear holonomy is non-abelian.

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
