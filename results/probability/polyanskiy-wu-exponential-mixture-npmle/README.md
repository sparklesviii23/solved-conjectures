# 85 · Polyanskiy–Wu, Example 3 - Logarithmic support size of the exponential mixture maximum likelihood estimator

[Question](problem.md) · [Written proof](paper.pdf) · [Source file](paper.tex) · [Exact checks](verify.py)

Suppose the true exponential rates lie in $[1,2]$. Fit the mixture over **all positive rates**. The proof gives an absolute constant $C$ such that, with probability tending to one, every exact nonparametric maximum likelihood estimator (NPMLE) has at most $C\log n$ atoms.

The proof counts zeros of the likelihood score in intervals $[T,2T]$. A Laplace transform test links a large zero count to a small empirical fluctuation. Laguerre moments control the fitted density at moderate rates. At high rates the proof combines estimates across intervals.

Run **sh verify.sh** with Python 3 to check the transform identities and the Gaussian limit variance integral in small cases. These checks do not establish the probabilistic estimates. The proof uses no computed values. External review is pending. No claim of priority is made.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
