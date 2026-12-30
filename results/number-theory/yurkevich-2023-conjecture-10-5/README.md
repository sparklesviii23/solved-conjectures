# 244 · Yurkevich, Conjecture 10.5 - Minimal number of rational diagonal variables for generalized Apéry sums

**Status: Proved**

For all positive integers $a,b$, the series with coefficient $\sum_{k=0}^n\binom nk^a\binom{n+k}k^b$ needs exactly $a+b$ variables in a rational diagonal.

The proof gives a rational function with that many variables. For the lower bound, it follows a branch of the series around its first positive singularity. The change in value is a real integral. As $t$ tends to zero, its leading term is a nonzero constant times $(\log(1/t))^{a+b-2}$. The monodromy bound of Harder and Kramer-Miller then gives the minimum.

The diagonal grade in that bound is the number of variables minus one. For this family the grade is $a+b-1$.

- [Question and sources](problem.md)
- [Proof](paper.pdf) and [TeX source](paper.tex)
- [Check](verify.py) and [record](verification.txt)

Run `sh verify.sh` here. The check extracts 191 coefficients by polynomial multiplication. It also checks the change of branch numerically in the central Delannoy case. The analytic lower bound is in the written proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
