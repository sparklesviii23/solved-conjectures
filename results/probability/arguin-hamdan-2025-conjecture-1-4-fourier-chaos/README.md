# 313 · Arguin and Hamdan, Conjecture 1.4 - Fourier coefficients of Gaussian multiplicative chaos at γ = 1/√2

**Status: Proved**

For the scale decomposition in the paper, the normalized Fourier coefficient converges in law.

$$
(n\log n)^{1/4} c_n\ \longrightarrow\ \sqrt{a(1)Y}\,G .
$$

Here $Y$ is the total mass of the critical measure with the square-root time normalization. The constant $a(1)>0$ depends on the covariance kernel. The independent random variable $G$ is a circular complex Gaussian with mean squared modulus one. Frequencies use $2\pi n$.

The squared modulus of the limit, conditional on $Y$, has an exponential distribution with mean $a(1)Y$. This gives the nontrivial limit for the absolute value in Conjecture 1.4.

The proof uses the quadratic variations of the Fourier martingale. A translation by half a wavelength bounds the early contribution. Conditioning on the field at a coarser scale identifies the contribution near time $\log n$.

## Files

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Numerical checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 and `shasum`. The numerical checks test the Brownian survival formulas, the variance constant and the cancellation estimate. The convergence proof is analytic.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
