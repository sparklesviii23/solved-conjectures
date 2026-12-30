# GEOMETRY-22: Conjecture 1.5

**Status: DISPROVED**

Source: Liviu Ornea, Misha Verbitsky, Victor Vuletescu, *Weighted Bott-Chern and Dolbeault cohomology for LCK-manifolds with potential* (2015), [arXiv:1504.01501](https://arxiv.org/abs/1504.01501). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Let (M, ω, θ) be a compact LCK manifold. Assume that ω is d_θ-exact. Then ω is d_θ d^c_θ-exact, that is, M is a LCK with potential.

## Result

Conjecture 1.5 as stated (a d_θ-exact LCK form ω on a compact LCK manifold is itself d_θd^c_θ-exact) is false. On the Hopf manifold (C^n\0)/⟨λz⟩, n >= 2, λ > 1, take β_q = q∂̄L + q̄∂L (L = log|z|^2, q a nonzero quadratic polynomial) and ω_ε = (Ω + ε dβ_q)/|z|^2: for small ε it is LCK with Lee form −dL and d_θ-exact, but ω_ε = d_θd^c_θψ for a real ψ would make εpL − F' (F' automorphic) pluriharmonic on C^n\0, so the real part of an entire E with TE − E = 2ε log λ·q for Tu = λ^{-2}u(λz), impossible since T fixes degree-2 parts. Derived independently twice. General criterion: ω = d_θd^c_θψ iff an obstruction class in coker(H^1_θ(M;R) -> H^{0,1}_θ(M)) vanishes. The weaker reading (M admits SOME LCK metric with potential) holds vacuously on Inoue S^0, S^±, OT (2,1),(3,1),(2,2) and on Kato surfaces, blow-ups, and LCK manifolds with a rational curve (no d_θ-exact LCK metric exists there), but stays open in dimension >= 3.

## Replay

Run from this folder:

```bash
read proof_attempt.md, counterexample.md, weighted_route.md; cd code && python hopf_counterexample.py && python lck_solvmanifolds.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
