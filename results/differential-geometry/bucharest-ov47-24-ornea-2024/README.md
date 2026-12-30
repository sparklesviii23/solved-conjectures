# OV47-24: Question 47.24

## Algebraic dimension of a cone quotient

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Meromorphic functions on a cone quotient lift to functions that are unchanged by the contraction. Extending them and examining the algebraic closure of the action turns the original dimension question into a count of independent rational invariants.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2208.07188) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let M = ⟨A⟩   M̃ be an LCK manifold with potential, M̃ its open al- gebraic cone, and GA the complex algebraic group obtained as the Zariski closure of ⟨A⟩ acting on the algebraic cone. In Exercise 33.21, it was shown that a mero- morphic function on Cn is ⟨A⟩-invariant if and only if it is GA -invariant. This n \0 implies that (roughly speaking) meromorphic functions on a Hopf manifold C⟨A⟩ are meromorphic functions on the orbit space of GA . The orbit space of GA on Cn \0 is quasi-projective, if one removes the unstable orbits, as follows from the geometric invariant theory; then its algebraic dimension is equal to its dimension. When M is a Hopf manifold, it seems that a(M ) is equal to dimC M − d, where d is the dimension of the general orbit of GA . Is it true that the algebraic dimension 2 We proved a special case of this result in Proposition 39.16. – 676 –               version 6.0, December 5, 2024 47.2.                                                       Complex geometry of LCK manifolds of M is dimC M − d? We expect this to be true, and the argument above should be sufficient to prove it for Hopf manifolds.

## Earlier result

Partial answer in the literature (no new result here). Diagonal Hopf case settled. arXiv:2503.19562 (Istrati-Otiman, Mar 2025), Prop. 4.4: "Let W_dλ be an n-dimensional diagonal Hopf manifold. Then a(W_dλ) = rank(ker ψλ)", where ψλ: Z^n -> C*, m -> λ^m. Our step, not stated in the paper: for diagonal A, the Zariski closure G_A of <A> is a diagonal torus of dimension n - rank(ker ψλ), so a = n - d as the question predicts. The book's footnoted Prop. 39.16 is a different, surface-normalization result. Non-diagonal Hopf manifolds and general LCK manifolds with potential remain open; the paper notes that algebraic dimension is not upper-semicontinuous [FP]..

## Earlier verification

Run from this folder:

```bash
none (literature result)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
