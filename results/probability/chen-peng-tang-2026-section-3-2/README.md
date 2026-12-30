# 153 · Chen–Peng–Tang, Section 3.2 - The minimax value of prior-agnostic forecast aggregation for two experts

**Status: Proved**

The proof gives the unrestricted minimax squared regret as a convergent series of rational numbers. The formula uses finite sums, products, divisions and comparisons. A bound on the remainder specifies how to obtain any required accuracy. The same calculation gives a rule for the two reported forecasts and a lower bound against all rules.

The value exceeds 0.02337880453867. This number is a lower bound from two specific models. The exact answer is the series in the paper. No elementary closed form or equality with the two-model bound is claimed. The worst-case size of the calculation grows quickly with the required precision.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Rational examples](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh** to check the lower bound and a small instance of the recurrence. The example uses a coarse grid to test the arithmetic.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
