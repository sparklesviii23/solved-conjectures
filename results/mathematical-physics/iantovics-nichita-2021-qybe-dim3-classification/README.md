# Iantovics & Nichita (2021), Remark 2(iii): constant quantum Yang–Baxter equation in dimension 3 — complete classification of the monomial stratum

- **Status:** Partially Solved — See Scope.
- **Original Paper:** "On the Colored and the Set-Theoretical Yang–Baxter Equations". László Barna Iantovics (Laszlo Barna Iantovics) and Florin Felix Nichita. *Axioms* 2021, 10(3), 146, Remark 2(iii) and Section 7. DOI: [https://doi.org/10.3390/axioms10030146](https://doi.org/10.3390/axioms10030146).
- **Original Open Question:** "For dimensions greater than 2, the problem of classifying the Yang–Baxter operators is an unsolved problem" (Remark 2(iii)). Section 7 adds that a complete computer calculation for n = 3 is still out of reach.
- **Result Summary:** This folder classifies completely all invertible monomial (permutation × diagonal) solutions R of R₁₂R₁₃R₂₃ = R₂₃R₁₃R₁₂ on C³. Exactly 73 set-theoretic braided bijections of X² exist, in 29 classes under relabeling. For each class, the weights and the moduli modulo gauge and scaling are given exactly as (C^×)^f × (finite group). 26 of the 29 classes lie outside the additive charge-conservation ansatz.
- **Keywords:** László Barna Iantovics, Laszlo Barna Iantovics, Florin Felix Nichita, Iantovics Nichita, On the Colored and the Set-Theoretical Yang–Baxter Equations, 10.3390/axioms10030146, Axioms 2021, constant quantum Yang–Baxter equation, QYBE, dimension 3, 9×9 R-matrix, classification, monomial R-matrix, set-theoretic Yang–Baxter equation, braid relation, Smith normal form, binomial equations, Hietarinta, additive charge conservation, UMFST, George Emil Palade University of Medicine Pharmacy Science and Technology of Târgu Mureș, Targu Mures.
- **Remaining open subcases:** the non-monomial invertible solutions in dimension 3 (for example Drinfeld–Jimbo type), GL₃-equivalence between monomial classes, and all of n ≥ 4.

## Results

1. **Reduction lemma.** An invertible monomial Ř = PR solves the braid relation if and only if the following two conditions hold. Its permutation r solves the set-theoretic braid relation. Its weights solve 27 binomial equations.
2. **Enumeration.** An exhaustive search over all 9! = 362,880 bijections of X² gives exactly 73 braided maps, in 29 classes under S₃ relabeling.
3. **Classification.** For each class, the admissible weights form Hom(Z⁹/Λ, C^×) = (C^×)^f × (finite). Up to diagonal gauge and scaling, the moduli space is Hom(K, C^×), where K is the group of gauge-invariant monomials. The table is in `classes.md` and `paper.pdf`. Count of classes by (moduli dimension, torsion): (0, –): 8, (0, Z/3): 2, (2, –): 1, (3, –): 13, (4, –): 3, (4, Z/2): 1, (8, –): 1 (the flip, giving all diagonal R).
4. **Relation to prior work.** Hietarinta (1993, solv-int/9306001) treats upper-triangular three-state solutions. Hietarinta–Martin–Rowell (2024, arXiv:2310.03816) classify all solutions under additive charge conservation. Here, 26 of the 29 monomial classes violate additive charge conservation under every relabeling.

## Files

- `enumerate.py`: exhaustive search over 9! bijections; writes `settheoretic_bijective_n3.json`.
- `classify.py`: Smith normal forms of the weight lattice and of the gauge-invariant lattice; writes `classes.json` and `classes.md`.
- `replay.py`: exact SymPy verification. Each class's generic solution satisfies the 27×27 braid relation, and R = PŘ satisfies the QYBE. Component counts match the Smith torsion, with explicit torsion solutions verified.
- `paper.pdf`, `paper.tex`, `table.tex`: statements, proofs and table.
- `verification.txt`: command output.

```sh
python -m pip install sympy
python enumerate.py && python classify.py && python replay.py
```

## Credit and reuse

The open problem is recalled by László Barna Iantovics and Florin Felix Nichita. The upper-triangular and additive-charge-conserving classifications are due to Jarmo Hietarinta, Paul Martin and Eric Rowell. This folder adds one complete stratum. The general problem remains open.

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
