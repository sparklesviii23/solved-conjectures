# OV47-44: Question 47.44

**Status: DISPROVED**

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let M be a Vaisman manifold. Is M always cone equivalent to a regular Vaisman manifold? For a Hopf manifold this is clearly true.

## Result

Answer to Question 47.44 is no. For k >= 3, ζ = e^{2πi/k}, |λ| > 1, the secondary Hopf surface M_k = (C^2∖0)/⟨diag(ζ,ζ^{-1}), λ·Id⟩ is a compact Vaisman surface with proper potential whose (unique) Kähler Z-cover is W_k = (C^2∖0)/Z_k, the A_{k-1} singularity minus its apex. If a regular Vaisman manifold M' had a cone biholomorphic to W_k, its cone would be Tot°(L) over a smooth base with finite π_1, hence X = CP^1, L = O(−k), cone (C^2∖0)/μ_k with scalar μ_k; lifting the biholomorphism to C^2∖0 and extending by Hartogs gives F with dF_0·diag(ζ,ζ^{-1})·dF_0^{-1} scalar, impossible for k >= 3. More generally, for finite G ⊂ U(n) acting freely on C^n∖0, (C^n∖0)/(G × ⟨λ⟩) is cone equivalent to a regular Vaisman manifold iff G consists of scalars (e.g. Q_8 and binary polyhedral groups give counterexamples). Sharp: for k = 2, M_2 is regular. 'Regular' is the book's Def. 11.1 (free T^2 action on leaves); under a quasi-regular reading the answer would be trivially yes.

## Replay

Run from this folder:

```bash
read proof.md
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
