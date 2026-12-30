# 83 · Iterated bootstrap risk for Gaussian covariance functionals in Banach spaces

**Minghao Li (2026) · Effective rank and bias reduction**

[Question](problem.md) · [Written proof](paper.pdf) · [Source file](paper.tex) · [Pairing check](verify.py)

For smoothness $s>2$, take $k=\lceil s\rceil-1$. The mean squared error is at most a constant depending only on $s$ times the larger of $1/n$ and $(r/n)^s$, where $r$ is the effective rank and $r\le n$.

The proof bounds the variance by a Gaussian Poincaré inequality. For the bias, it expands the functional at the true covariance. Each bootstrap difference on a polynomial removes one term in a sum over Gaussian pairings. The remaining terms each contain a factor of at least $1/n$ in the denominator.

The bound concerns the exact bootstrap expectations. Additional error from a simulation is outside the result. Run **sh verify.sh** with Python 3 to check small pairing formulas. The proof uses no computed values. External review is pending. No claim of priority is made.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
