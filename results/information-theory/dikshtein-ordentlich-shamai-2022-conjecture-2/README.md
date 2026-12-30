# 107 · Dikshtein–Ordentlich–Shamai, Conjecture 2 - Aligned Z channels minimize shared information

**Status: Proved**

Two observations of a fair bit are independent given the bit. Fix the information that each observation carries about the bit. Aligned Z channels minimize the mutual information between the observations. They also maximize the information about the bit when the observations are combined.

This result includes arbitrary finite output alphabets. The proof first reduces each posterior distribution to at most three bias values. A log-concavity argument then gives two channels that reveal the same input symbol.

The direction of the optimization matters. Conjecture 2 concerns the minimum shared information. Conjecture 1 in the same paper asks about the maximum.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks test the derivative and posterior identities used in the proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
