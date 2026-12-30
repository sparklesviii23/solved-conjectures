# OV47-83: Question 47.83

**Status: PROVED**

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> The Heisenberg-type Vaisman nilmanifold has vanishing holo- morphic sectional curvature (Exercise 8.14). Let M be a compact Vaisman mani- fold, and Σ its canonical foliation. As usual, we consider Σ as a transversal Käh- ler foliation and treat the leaf space of Σ as a Kähler manifold. Assume that the holomorphic sectional curvature of the transversal Kähler structure on this leaf space vanishes. Can we prove that M is biholomorphic to a finite quotient of the Heisenberg-type Vaisman nilmanifold?

## Result

Answered positively (paper.pdf): a compact Vaisman manifold M whose canonical foliation has transversal Kaehler structure with vanishing holomorphic sectional curvature is biholomorphic to a finite quotient of a Heisenberg-type Vaisman nilmanifold, regular or not. Proof: vanishing holomorphic sectional curvature of a Kaehler metric means flatness; by the Vaisman structure theorem M is a mapping torus over a compact Sasakian S with the same transversal structure, so S has constant phi-sectional curvature -3 (K(X, phi X) = K^T - 3); by Tanno, the universal cover of S is the Heisenberg group with its standard Sasakian structure; then pi_1(M) is a discrete cocompact subgroup of (H x R) x| U(n-1) acting holomorphically on the universal cover H x R (cone, t = log r), and Auslander's almost-Bieberbach theorem gives a finite-index lattice Lambda in H x R. Relies on standard results cited (Ornea-Verbitsky structure theorem, Blair, Tanno, Auslander).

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
