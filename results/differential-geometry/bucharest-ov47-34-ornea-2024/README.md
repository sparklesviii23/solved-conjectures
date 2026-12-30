# OV47-34: Question 47.34

**Status: PROVED**

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let M be an LCK manifold with potential. Assume that the Ko- daira dimension of M is non-negative. Will it follow that M is Vaisman and quasi- regular? We expect that the answer is positive.

## Result

Q47.34 (LCK with potential and κ(M) >= 0 ⇒ Vaisman and quasi-regular?) answered yes in every dimension. Write M = (W∖0)/⟨A⟩ with A a linear contraction and G_A the Zariski closure of ⟨A⟩. If dim G_A >= 2 (A has a unipotent part, or the torus part has dim >= 2) then H^0(M, K^k) = 0 for all k >= 1: pluricanonical forms are G_A^0-invariant (Liouville argument), and a bounded one-parameter degeneration inside G_A^0 that kills a tangent vector forces the lifted form to vanish (Hadamard's inequality). If dim G_A = 1, A is semisimple, M is Vaisman (book Thm 16.14) and every Vaisman metric on M is quasi-regular. This avoids the orbifold-boundary gap in the book's Remark 47.33 (X uniruled does not control κ(K_X + Δ)). Dimension 2 (separate argument): an LCK surface with potential has no rational curves (a lift to the Kähler cover would have ∫dd^cφ = 0), so it is minimal and non-Kähler; κ >= 0 excludes class VII, so by Belgun's classification it is a Kodaira or properly elliptic surface, Vaisman, and every compact curve is tangent to the canonical foliation, making every Vaisman metric quasi-regular. The same argument shows every minimal compact LCK surface with κ >= 0 is Vaisman and quasi-regular.

## Replay

Run from this folder:

```bash
read proof.md and dim2.md
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
