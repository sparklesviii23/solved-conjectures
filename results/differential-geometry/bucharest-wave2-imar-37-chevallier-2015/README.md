# WAVE2_IMAR-37: Conjecture 8.1

**Status: DISPROVED**

Source: Nicolas Chevallier, Augustin Fruchard, Costin Vîlcu, *Envelopes of α-sections* (2015), [arXiv:1509.02084](https://arxiv.org/abs/1509.02084). Field: Complex & Differential Geometry.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Conjecture 8.1 . For any convex bodies K, L with K ⊂ L, and any α ∈ ]0, 12 [ , there exists an α-section of L which is a β-section of K for some β ≤ α.

## Result

Conjecture 8.1 (convex K ⊂ L, α ∈ (0,1/2): some α-section of L is a β-section of K with β <= α; proved in the plane by Fruchard–Magazinov) is false in R^d for every d >= 11. For origin-symmetric K ⊂ L and α = 1/2 − η, t_X(u) = η|X|/A_X(u) + O(η^2) uniformly (Brunn), so the conjecture fails for α near 1/2 whenever A_L(u)/|L| > A_K(u)/|K| for all u. Taking ρ_L = ρ_K + ε ρ_K^{2−d} raises every central section by ε|S^{d−2}| and the volume by ε∫ρ_K, so it suffices that max_u A_K(u)·∫_S ρ_K < |S^{d−2}||K|. For the unit cube (Ball: max section √2) this is c_d = |S^{d−2}|/∫_S ρ_Q > √2, true for d >= 11 (c_11 = 1.42774, recomputed independently; c_d increasing, monotone bound for d >= 15); smooth C^2_+ approximations of the cube keep it. Dimensions 3..10 remain open (first-order symmetric counterexamples impossible in d <= 4 by Busemann–Petty / intersection bodies; numerics suggest d = 9, 10 also fail with ρ^{-6} perturbations).

## Replay

Run from this folder:

```bash
read proof_attempt.md; cd code/lp && python cd_bound.py && python cd_check.py
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
