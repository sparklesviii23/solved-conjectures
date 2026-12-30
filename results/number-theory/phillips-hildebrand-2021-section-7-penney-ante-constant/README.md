# 327 · Phillips–Hildebrand, Section 7 - Transcendence and rational approximation of the Penney-Ante constant

**Status: Partially proved**

The limiting proportion $\alpha$ of optimal first-player strings is transcendental. Its irrationality exponent is exactly 2. This proves the irrationality assertion in Section 7 of Reed Phillips and A. J. Hildebrand, [The Number of Optimal Strategies in the Penney-Ante Game](https://math.colgate.edu/~integers/v27/v27.pdf). The question of normality in base two remains open here.

The proof derives a functional equation from the counting recurrence. A polynomial argument proves transcendence. Reduction modulo two then bounds the error orders of rational approximations.

The limit from the recurrence and the series starts with $0.04062582064001969$ in base ten. This differs from the decimal in equation (1.3) of the source. Its binary expansion starts with two zeros followed by the digits printed in (7.1). Adding these leading zeros preserves the limiting frequencies of binary strings.

## Files and checks

- [Problem, source and scope](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3. The program checks the game for lengths 3 through 9 and the functional equations through degree 2,048. It bounds the tail of the series to certify 1,024 binary digits. It also checks rational approximations at 37 orders. These checks do not prove normality.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
