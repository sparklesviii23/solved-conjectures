# 86 · Polyanskiy–Wu, Section 5.6 - Support size of the multivariate Gaussian mixture maximum likelihood estimator

[Question](problem.md) · [Written proof](paper.pdf) · [Source file](paper.tex) · [Exact checks](verify.py)

For fixed dimension $d$ and a fixed subgaussian mixing distribution, every exact nonparametric maximum likelihood estimator (NPMLE) with standard Gaussian noise has at most $C(\log n)^{20d^2}$ support points with probability tending to one. The fit allows all probability measures on $\mathbb R^d$. The exponent is an upper bound.

The proof studies how the maximum log likelihood changes when the observations move. A local polynomial approximation bounds the number of independent directions in which the fitted weights can respond. A matrix argument converts this estimate to a bound on the number of atoms. The proof does not assume separation of the atoms or a unique fitted mixing law.

Run **sh verify.sh** with Python 3 to check the moving projection identity in small rational examples. The proof uses no computed values. External review is pending. No claim of priority is made.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
