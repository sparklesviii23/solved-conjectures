# 116 · Norrbo–Peláez–Wu, Section 1 - A boundedness criterion for generalized Hilbert operators on Hardy spaces

**Status: Proved**

For $2<p<\infty$, the generalized Hilbert operator is bounded on $H^p$ exactly when the radial test below is finite. The test only uses the derivative of the analytic symbol. It also gives the squared operator norm up to factors that depend on $p$.

Let $p'=p/(p-1)$ and $q=p/(p-2)$. Use normalized arc measure $m$ on the unit circle. For each nonnegative $h$ in the unit ball of $L^q(m)$, form

$$
(1-r)^{2/p'}\int_{\mathbb T}|g'(r\zeta)|^2 h(\zeta)\,dm(\zeta).
$$

The test requires a uniform bound on the $L^q$ norm of these functions of $r$ with respect to $dr/(1-r)$. The proof gives an equivalent test with smooth blocks of Taylor coefficients.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks cover moment differences and monomial examples. The uniform estimates are in the written proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
