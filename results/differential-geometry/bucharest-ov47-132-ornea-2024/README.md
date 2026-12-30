# OV47-132: Question 47.132

**Status: DISPROVED**

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> All known examples of complex, complete affine manifolds ad- mitting an LCK metric are in fact Vaisman nilmanifolds, that is, nilmanifolds of Heisenberg type (Example 43.16). Are all complex, complete affine manifolds ad- mitting an LCK metric this type? The OT-manifolds are flat affine complex mani- folds, but they are never complete: their universal covering is Cr × Hk .

## Result

Answered negatively as literally stated (paper.pdf): a secondary Kodaira surface is a compact complex complete affine manifold (quotient of C^2 by an affine group, Kodaira) that is Vaisman (Belgun), but it is not a nilmanifold: conjugation by an element rotating the base elliptic curve acts on Lambda = Gamma_0/Z(Gamma_0) by a root of unity zeta != 1, which is not unipotent, so pi_1 is not nilpotent. Caveat: it is a finite quotient (infra-nilmanifold) of a Heisenberg-type Vaisman nilmanifold, so if the question was meant up to finite covers it remains open. See also OV47-133 (non-abelian monodromy).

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
