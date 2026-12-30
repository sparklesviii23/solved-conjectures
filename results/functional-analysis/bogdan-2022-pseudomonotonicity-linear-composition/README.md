# Bogdan (2022): pseudomonotonicity under composition with a bounded linear operator

- **Status:** Solved.
- **Original Paper:** "Fan-Hemicontinuity for the Gradient of the Norm in Hilbert Space". Marcel Bogdan. *Mathematica Slovaca* 72 (2022), 1567–1572. DOI: [https://doi.org/10.1515/ms-2022-0107](https://doi.org/10.1515/ms-2022-0107). Follow-up: Bogdan, *Topological Methods in Nonlinear Analysis* 66 (2025) 71–89, [https://doi.org/10.12775/tmna.2024.061](https://doi.org/10.12775/tmna.2024.061).
- **Original Open Question:** Is (Brézis / topological) pseudomonotonicity of a nonlinear operator T preserved under composition with a continuous linear operator L, in the forms L*∘T∘L, T∘L and L∘T? Give exact necessary and sufficient conditions or a counterexample.
- **Result Summary:** L*∘T∘L is always pseudomonotone, and always Fan-hemicontinuous, when T has the same property. In an infinite-dimensional real Hilbert space, L∘T is pseudomonotone for every bounded pseudomonotone T exactly when L = λI + C with λ > 0 and C compact, or L = 0. T∘L is pseudomonotone for every bounded pseudomonotone T exactly when L = λI + C with λ > 0 and C compact, or L = 0. For continuous T only, λ = 0 is also allowed.
- **Keywords:** Marcel Bogdan, Bogdan 2022, Mathematica Slovaca, 10.1515/ms-2022-0107, Fan-hemicontinuity, Ky Fan hemicontinuous, Brezis pseudomonotone, Brézis pseudomonotone, topological pseudomonotonicity, composition with linear operator, L*TL, compact perturbation of identity, essential spectrum, variational inequality, UMFST, George Emil Palade University of Medicine Pharmacy Science and Technology of Târgu Mureș, Targu Mures.
- **Remaining open subcase:** none for the question as formalized. A nonzero compact L fails for a suitable discontinuous T (Theorem 4).

## Scope and source note

The full text of the 2022 article was not available during this work. The question above is the formalization used here. Please compare it with the source. The definitions follow Bogdan (2025), Section 1, which restates the 2022 definitions.

## Results

1. **Theorem 1 (two-sided composition).** Let L: Y → X be bounded and linear, with L(D) ⊆ K. If F: K → X* is pseudomonotone or Fan-hemicontinuous, then L*∘F∘L: D → Y* has the same property. The proof also applies to nets. The argument is elementary and is included for completeness.
2. **Theorem 2 (L∘T).** In an infinite-dimensional real Hilbert space, L∘T is pseudomonotone for every bounded pseudomonotone T if and only if L = λI + C with λ > 0 and C compact, or L = 0.
3. **Theorem 3 (T∘L).** T∘L is pseudomonotone for every bounded continuous pseudomonotone T if and only if L = λI + C with λ ≥ 0 and C compact. For λ > 0, continuity of T is not necessary.
4. **Theorem 4 (compact L, discontinuous T).** For every compact L ≠ 0 there is a bounded pseudomonotone T with T∘L not pseudomonotone. T is the identity plus bumps on small disjoint balls around the points L z_n. So, over all bounded pseudomonotone T, T∘L is pseudomonotone if and only if L = λI + C with λ > 0, or L = 0.
5. **Counterexamples.** If L is not a compact perturbation of a scalar, an orthogonal projection P gives a weakly null sequence with ⟨LPz_n, z_n⟩ ≤ −1. If L is compact and nonzero, T(x) = ‖x‖x makes L∘T fail. If λ < 0, T = I fails.

## Files

- `paper.pdf`, `paper.tex`: full statements and proofs.
- `replay.py`: exact SymPy checks of the identities and the explicit counterexample values.
- `verification.txt`: output of `python replay.py`.

```sh
python -m pip install sympy
python replay.py
```

## Credit and reuse

The question comes from the work of Marcel Bogdan (UMFST Târgu Mureș). The definitions and the Fan-hemicontinuity framework are his. Any error in this note belongs to this note.

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
