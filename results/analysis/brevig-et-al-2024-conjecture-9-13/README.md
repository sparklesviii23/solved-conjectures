# 182 · Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.13 - Fourier continuity for Paley–Wiener extremizers

**Status: Proved**

For $1<p<\infty$, the Fourier transform of the point evaluation extremizer is integrable and continuous on $(-\pi,\pi)$.

For $p>2$ the proof gives the bound

$$|\widehat{\varphi_p}(\xi)|\le C_p(\pi-|\xi|)^{2/p-1}.$$

The proof estimates the sum of the extremizer and its translate by one. Orthogonality at consecutive zeros and a bound on local mass give the required decay. The argument leaves the sign and monotonicity questions in Conjecture 9.14 separate.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Checks of the exponents and scalar inequalities](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
