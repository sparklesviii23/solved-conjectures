# ANALYSIS-5: Introduction, decay estimate (1.5)

**Status: PROVED**

Source: Liviu I. Ignat, Tatiana I. Ignat, Denisa Stancu-Dumitru, *A compactness tool for the analysis of nonlocal evolution equations* (2013), [arXiv:1301.6019](https://arxiv.org/abs/1301.6019). Field: Analysis / PDE / Operator Algebras.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> the following holds: d 1 (1.5) ku(t)kLp (Rd ) ≤ C(p, d, kϕkL1(Rd ) , kϕkL∞ (Rd ) )(t + 1)− 2 (1− p ) . 4 L. I. IGNAT This decay property has been obtained in [14] by the so-called Fourier Splitting method [25, 26, 27] and in a more general setting in [16]. When p = 2 a similar argument has also been used in [28]. As far as the authors know, the case p = ∞ in (1.5) is open.

## Result

The open case p = ∞ of decay estimate (1.5) holds: for u_t = J*u − u + G*(|u|^{q−1}u) − |u|^{q−1}u on R^d, every q > 1, every d >= 1 and all (sign-changing) data φ ∈ L^1∩L^∞, ‖u(t)‖_∞ <= C(d,J,‖φ‖_1,‖φ‖_∞)(1+t)^{-d/2}, with C independent of q and G; needs only J >= 0, ∫J = 1, J symmetric and positive a.e. near 0, G >= 0, ∫G <= 1 (no moment conditions). Proof: the nonlinear term never increases any L^r norm (Hölder at the equality exponent); a kernel split J = J_b + J_s damps spikes exponentially; a nonlocal Nash inequality with a Stroock–Varopoulos energy estimate drives a Moser-type iteration over exponents 2^j up to log T with time windows that keep the constant independent of T. Interpolation also gives (1.5) with a constant independent of p.

## Replay

Run from this folder:

```bash
read proof.md; cd code && python -I sanity_d1.py && python -I ineq_check.py (sanity_d1_long.py, sanity_d2.py take minutes)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
