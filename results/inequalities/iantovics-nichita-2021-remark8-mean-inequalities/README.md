# Iantovics & Nichita (2021), Theorem 4 and Remark 8: exponential–mean inequalities

- **Status:** Disproved (Exact Counterexample) for the printed lower bounds; a sharp corrected n-variable theorem is proved.
- **Original Paper:** "On the Colored and the Set-Theoretical Yang–Baxter Equations". László Barna Iantovics (Laszlo Barna Iantovics) and Florin Felix Nichita. *Axioms* 2021, 10(3), 146, Section 3, Theorem 4 and Remark 8. DOI: [https://doi.org/10.3390/axioms10030146](https://doi.org/10.3390/axioms10030146).
- **Original Open Question:** "It is an open problem to generalize the above inequalities" (Remark 8). The proposed generalization is log₃(3^∛(ab) + 3^∛(bc) + 3^∛(ca) − 3^∛a − 3^∛b − 3^∛c + 1) ≤ ∛(abc) ≤ (a+b+c)/3 ≤ log_∛3(∛3^a + ∛3^b + ∛3^c) − 3 for all a, b, c > 0.
- **Result Summary:** The three-variable lower bound fails at (1/8, 8, 8). The first inequality of Theorem 4 fails at a = b = 1. Both lower bounds become sharp and true on [1, ∞)ⁿ for every n, with constant ±B in place of ±1 and equality if and only if min aᵢ = 1. The right-hand inequalities hold for every n ≥ 2, with equality if and only if all variables are equal.
- **Keywords:** László Barna Iantovics, Laszlo Barna Iantovics, Florin Felix Nichita, Iantovics Nichita, On the Colored and the Set-Theoretical Yang–Baxter Equations, 10.3390/axioms10030146, Axioms 2021, Theorem 4, Remark 8, exponential mean inequality, geometric mean, arithmetic mean, log-sum-exp, inclusion–exclusion inequality, mixed difference, absolutely monotone function, Touchard polynomials, counterexample, UMFST, George Emil Palade University of Medicine Pharmacy Science and Technology of Târgu Mureș, Targu Mures.
- **Remaining open subcase:** none of the three requested items. A further question outside the source problem remains: the exact validity region of the printed (false) bound in (0, ∞)³. That region contains [1, ∞)³, excludes (1/8, 8, 8), and also contains some points with all cube roots below 1.

## Results

1. **Counterexample to Remark 8 (lower bound).** At (a, b, c) = (1/8, 8, 8) the argument of log₃ is 70 − √3 > 27. So the left side is log₃(70 − √3) ≈ 3.844341 > 3, but ∛(abc) = 2.
2. **Counterexample to Theorem 4 (first inequality).** At a = b = 1, log₂(3) > 1 = √(ab). The printed proof shows log₂(2^√a + 2^√b − 1) ≤ √a + √b, which is true. Exact region: with x = √a and y = √b, the inequality holds if and only if x > 1 and y ≥ y*(x). Here y*(x) > 1 is the unique root of 2^(xy) − 2^y − 2^x + 1.
3. **Sharp n-variable theorem.** Let B > 1, aᵢ ≥ 1 and xᵢ = aᵢ^(1/n). Then log_B(Σ_{S ⊊ [n]} (−1)^(n−1−|S|) B^((∏_{i∈S} aᵢ)^(1/n))) ≤ (a₁⋯aₙ)^(1/n). The empty set contributes (−1)^(n−1)·B. Equality holds if and only if min aᵢ = 1. The proof writes the defect as an n-th mixed difference of ψ(v) = B^(e^v), whose derivatives are all positive. Examples:
   - n = 2: log₂(2^√a + 2^√b − 2) ≤ √(ab) for a, b ≥ 1.
   - n = 3: log₃(3^∛(ab) + 3^∛(bc) + 3^∛(ca) − 3^∛a − 3^∛b − 3^∛c + 3) ≤ ∛(abc) for a, b, c ≥ 1.
4. **Printed constants.** For odd n, the printed "+1" form holds strictly on [1, ∞)ⁿ. So Remark 8 as printed is true for a, b, c ≥ 1. For even n, the printed "−1" form fails on the whole face min aᵢ = 1.
5. **Right-hand chain for all n ≥ 2.** G ≤ A ≤ log_ⁿ√n(Σ ⁿ√n^(aᵢ)) − n, with equality if and only if a₁ = … = aₙ. The proof uses AM–GM and Jensen's inequality.

## Files

- `paper.pdf`, `paper.tex`: statements and proofs.
- `replay.py`: exact SymPy checks of the counterexamples and the face identities (n ≤ 6), and the Touchard positivity of ψ^(k) (k ≤ 8). Interval-arithmetic checks cover the two-variable region and the random interior points.
- `verification.txt`: output of `python replay.py`.

```sh
python -m pip install sympy mpmath
python replay.py
```

## Credit and reuse

The inequalities and the open problem are due to László Barna Iantovics and Florin Felix Nichita. Their convexity argument gives the right-hand chain for all n. This note corrects the domain of the lower bounds and generalizes them.

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
