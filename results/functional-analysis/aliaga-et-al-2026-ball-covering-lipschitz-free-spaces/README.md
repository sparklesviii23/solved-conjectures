# 117 · Aliaga et al., Questions 1–3 - A nonseparable Banach space whose Lipschitz-free space has the ball-covering property

**Status: Proved**

Take the real space $X=\ell_\infty\oplus_\infty c_0$ with its norm metric. It is nonseparable. Countably many closed balls cover the unit sphere of its Lipschitz-free space, and each ball avoids zero.

The proof uses maxima of finitely many coordinate functions with rational offsets. The null sequence in the second summand supplies a constant term by taking a limit. The resulting tests separate all free-space elements, including those with infinite support.

This answers the question about nonseparable Banach spaces with their norm metrics.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks verify the distances used to force the test functions on finite balls.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
