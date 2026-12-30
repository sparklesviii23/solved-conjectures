# OV47-10: Question 47.10

**Status: DISPROVED**

Source: Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let (M, θ, ω) be a compact LCK manifold such that ω = dθ dcθ φ, that is, ω has a dθ dcθ -potential. In Theorem 19.17 we prove that M admits an LCK metric ω ′ with LCK potential. It is not clear whether ω itself has a positive dθ dcθ - potential; we expect that there exist counterexamples. – 673 –                        version 6.0, December 5, 2024 47.                                                               Open qestions

## Result

Answer to Q47.10 is no: an LCK form with a real d_θd^c_θ-potential need not have a positive one. On the Hopf manifold (C^n∖0)/⟨z ↦ λz⟩, λ > 1 real, n >= 2: (A) Φ_a = (|z|^2 + 4 Re z1z2)|z|^{2(a−1)} with a near 1 (e.g. a = 21/20, 2a not an integer) is strictly psh and homogeneous of degree 2a, so ω_a = |z|^{-2a}dd^cΦ_a is LCK; weight-λ^{2a} pluriharmonic functions are Re of homogeneous polynomials of degree 2a, hence zero, so the potential Φ_a/|z|^{2a} is unique and equals −1 at (1,−1,0,…)/√2. (B) With the standard Lee class: ψ = |z|^2 − Re(z1^3)/|z| − Re(z1^6)/(16|z|^4) gives an LCK form whose potentials are (ψ + Re q)/|z|^2 (q quadratic), none positive since the cube-root-of-unity average kills Re q and Σψ(p_j) = −3/16 (Levi positivity certified by exact-rational interval arithmetic). Consistent with Theorem 19.17 (the standard Hopf metric has potential 1).

## Replay

Run from this folder:

```bash
read proof.md; cd code && python verify_B.py && python check_levi.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
