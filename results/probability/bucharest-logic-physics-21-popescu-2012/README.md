# LOGIC_PHYSICS-21: Open Problem 1

**Status: PROVED**

Source: Ionel Popescu, *Local Functional Inequalities in One Dimensional Free Probability* (2012), [arXiv:1209.2970](https://arxiv.org/abs/1209.2970). Field: Probability & Potential Theory.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> For p = 3/2 we do not have a counterexample to (6.1) nor a proof of validity of it. We post this as an open problem here. Open Problem 1. There is a constant C > 0 such that for any probability measures µ, ν on [−2, 2], CH(µ, ν) ≤ ( ∫ |Hµ − Hν|^{3/2} dα )^{4/3}.

## Result

Yes. The equivalent trigonometric form (6.2) of the source holds at p = 3/2: Σ c_n²/n ≤ C(∫|Σ c_n sin nt|^{3/2} sin^{1/2} t dt)^{4/3}. Proof: a positive kernel bound for the coefficient sum and a dyadic L^{3/2} bilinear estimate. For general measures this uses the approximation equivalence stated in the source; for measures with C^1 density difference it is direct.

## Files

* [`paper.pdf`](paper.pdf): the note with the full argument.
* [`paper.md`](paper.md): the same note in Markdown.
* [`paper.tex`](paper.tex): LaTeX source.
* [`code/`](code/): scripts for the computations.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
