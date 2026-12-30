# Bogdan (2025): which reflexive Banach spaces make the norm gradient Fan-hemicontinuous?

- **Status:** Partially Solved — See Scope.
- **Original Paper:** "Fan-hemicontinuity for the gradient of the norm in several reflexive Banach spaces". Marcel Bogdan. *Topological Methods in Nonlinear Analysis* 66(1) (2025), 71–89, Sections 3 and 6. DOI: [https://doi.org/10.12775/tmna.2024.061](https://doi.org/10.12775/tmna.2024.061). Earlier: Bogdan, *Mathematica Slovaca* 72 (2022), [https://doi.org/10.1515/ms-2022-0107](https://doi.org/10.1515/ms-2022-0107).
- **Original Open Question:** "The aim of the present study is to establish whether the positive result on Fan-hemicontinuity can be extended to an arbitrary reflexive Banach space" (Bogdan 2025, abstract). Characterize the reflexive spaces X where ∇‖·‖ is Fan-hemicontinuous on every scalarly-positive closed convex subdomain.
- **Result Summary:** An exact intrinsic characterization is proved: the property holds if and only if weak limits of ∇‖x_n‖ never exceed ∇‖x‖ on the subdomain. A weakly sequentially continuous duality map (Browder) is sufficient, so Hilbert spaces, ℓ^p and finite-dimensional spaces qualify. For every p ≠ 2, explicit counterexamples show failure in L^p(0,1).
- **Keywords:** Marcel Bogdan, Bogdan 2025, Topological Methods in Nonlinear Analysis, TMNA, 10.12775/tmna.2024.061, 10.12775/TMNA.2024.061, Fan-hemicontinuity, Ky Fan hemicontinuous, gradient of the norm, duality map, weakly sequentially continuous duality map, Browder property, Opial property, Kadec–Klee, l^p, L^p, scalarly-positive set, variational inequality, UMFST, George Emil Palade University of Medicine Pharmacy Science and Technology of Târgu Mureș, Targu Mures.
- **Remaining open subcase:** whether the property is equivalent to Browder's property. Opial's property is not sufficient (Theorem 6).

## Definitions used

X is a smooth reflexive real Banach space. j(x) = ∇‖x‖ for x ≠ 0. A set K is scalarly-positive if ⟨j(u), v⟩ ≥ 0 for all u, v in K. In a Hilbert space this is the 2022 condition ⟨u, v⟩ ≥ 0. Property (P) means that j is Fan-hemicontinuous on every nonempty closed convex scalarly-positive K that does not contain 0.

## Results

1. **Theorem 1 (exact characterization).** X has (P) if and only if the following holds. Let x_n ⇀ x in such a K, with j(x_n) ⇀ φ. Then ⟨φ, y⟩ ≤ ⟨j(x), y⟩ for every y in K. The proof uses the closed convex cones {t u : u ∈ K, 1 ≤ t ≤ S}.
2. **Corollary 2 (testable necessary condition).** Let r < ‖x‖/3, (x_n) in the ball B̄(x, r), x_n ⇀ x and j(x_n) ⇀ φ. Then ⟨φ − j(x), x⟩ + r‖φ − j(x)‖ ≤ 0. Every ball B̄(e, r) with r < ‖e‖/3 is scalarly-positive.
3. **Theorem 3 (sufficient condition).** If a duality map J_μ is sequentially weak-to-weak continuous, then X has (P). This covers Hilbert spaces, ℓ^p (1 < p < ∞) and finite-dimensional smooth spaces.
4. **Theorem 4 (L^p, p ≠ 2).** Explicit sets in L^p(0,1) give failure for every p in (1, ∞) except p = 2. The data are x = 1, x_n = 1 + ½ r_n 1_E (Rademacher) and y = 1 − τ 1_E. The same construction works in any L^p(ν) with an atomless part. This gives a proof of the negative L^p statement in the 2025 abstract.
5. **Theorem 5 (symmetric positivity is not enough).** Definition 3.1 of the 2025 paper uses ⟨J_p x, y⟩ + ⟨J_p y, x⟩ ≥ 0. An explicit set in ℓ^3 satisfies this condition, but ∇‖·‖₃ is not Fan-hemicontinuous on it. Theorem 3.3 of the 2025 paper holds under the one-sided condition of the definition above.
6. **Theorem 6 (Opial is not enough).** X = ℓ² ⊕₂ ℓ⁴ is uniformly convex and has Opial's property, but it fails (P). An explicit set inside a small ball shows this. So Kadec–Klee, uniform convexity and Opial's property are each insufficient. Among reflexive spaces, Schur spaces are finite-dimensional and have (P).
7. **Hilbert-perturbation theorem (evidence on necessity).** Let X = ℝ ⊕ ℓ² with the norm N = E + (1/50)·a·Σw_k³/E³. This norm is smooth, convex and equivalent to the Hilbert norm. No duality map of this space is weakly sequentially continuous, because j(0, eₙ) ⇀ (1/50, 0) ≠ 0. The space still fails (P): an explicit scalarly positive set with x = (0, e₁ − e₂) and y = (1, 0) reduces the failure to 49/27 < 2. So a failure of Browder's property at 0 is detected by (P) here. This supports, but does not prove, the conjecture that (P) and Browder's property are equivalent.

## Files

- `paper.pdf`, `paper.tex`: statements and proofs.
- `replay.py`: interval-arithmetic certificates for the L^p counterexamples (p = 5/4, 3/2, 3, 4, 7), the ℓ^3 example (branch-and-bound positivity on the convex hull), the ℓ² ⊕₂ ℓ⁴ example and the sufficiency inequality.
- `verification.txt`: output of `python replay.py`.

```sh
python -m pip install mpmath
python replay.py
```

## Credit and reuse

The question, the Fan-hemicontinuity framework, the Hilbert result and the ℓ^p result are due to Marcel Bogdan (UMFST Târgu Mureș). This note only adds the characterization and the counterexamples. Corrections are welcome.

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
