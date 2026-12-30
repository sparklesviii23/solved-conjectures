# 274 · Aryeh Kontorovich, Introduction - The 8/9 bound for total variation under homogenization

**Status: Disproved**

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact checks](verify.py)

Three pairs of probability measures on five outcomes give a ratio of $1350/2011$, below $8/9$. The ratio compares the total variation of the original products with that of the products of the two averages. The counterexample also works with strictly positive probabilities.

The limiting ratio is $9/14$. This gives an upper bound on the best universal constant. It is the exact constant in each of two cases.

- At most two pairs differ.
- In every pair the two densities are proportional wherever both are positive.

**The unrestricted optimum remains open here.** The example uses five outcomes. It does not settle the Bernoulli question.

Run **sh verify.sh** with Python 3 to check 99 rational examples, a strictly positive example, and the arithmetic for the two sharp bounds. External review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
