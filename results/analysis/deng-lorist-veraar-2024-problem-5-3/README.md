# 128 · Deng–Lorist–Veraar, Problem 5.3 - Sharp lower Fourier interval decompositions in scalar Lᵖ

**Status: Proved**

For $1<p<2$ and $p'=p/(p-1)$, the $\ell^{p'}$ norm of the $L^p$ norms of the Fourier interval projections is at most $C_p$ times the $L^p$ norm of the input. The constant is independent of the interval partition. No smaller outer exponent works.

The proof puts each projection on a separate copy of the circle. It chooses the measure of each copy so that the weak type $(1,1)$ estimate and the $L^2$ estimate hold together. Optimizing these weights gives the endpoint.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks cover the interpolation exponents, the weight optimization and the projection multipliers.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
