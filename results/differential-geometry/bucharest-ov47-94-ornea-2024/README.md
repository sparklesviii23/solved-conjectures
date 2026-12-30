# OV47-94: Question 47.94

**Status: PROVED**

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Recall that a real (1,1)-form on a complex manifold is called pseu- do-Kähler if it is nowhere degenerate and closed. In this case, it defines a pseudo- Riemannian metric, and its signature is constant. In [Pet], J. Petean obtained a as shown in [AN], any SKT nilmanifold is 2-step nilpotent, and hence the result of [FV] is valid. We are grateful to Alexandra Otiman for this observation. – 696 –                            version 6.0, December 5, 2024 47.8.                                                LCK reduction and LCS geometry classification of pseudo-Kähler metrics on complex surfaces. In particular, he has constructed a locally invariant pseudo-Kähler metric on a Kodaira surface (that is Vaisman), see Exercise 8.16. It is not hard to see that a manifold with H 1,1 (M ) = 0 does not admit a pseudo-Kähler metric; in particular, a Hopf manifold is never pseudo-Kähler. What other Vaisman and LCK manifolds admit (and do not admit) pseudo-Kähler metrics? Can a compact Vaisman manifold M , dimC M > 2 admit a pseudo-Kähler metric? We do not seem to have an example. The Heisenberg-type Vaisman nilmanifold of dimension > 2 does not admit a pseudo-Kähler metric by Exercise 8.16.

## Result

Negative answer, in a stronger form: a compact Vaisman manifold of complex dimension at least 3 has no symplectic form, so no pseudo-Kähler metric. The same holds for compact LCK manifolds with potential of complex dimension at least 3. The proof uses the splitting theorem of Bazzoni–Marrero–Oprea (arXiv:1512.00491) and basic cohomology of Sasakian manifolds. The open-ended part of the question is not answered.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Replay

Run from this folder:

```bash
python3 -I code/heis_check.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
