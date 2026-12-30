# 129 · Jal, Question 3.1.2 - A non-real-rooted non-nesting rook polynomial on a 332/1-avoiding skew shape

**Status: Disproved**

The board with outer partition $(12,12,8,6,6,6,6,2,2,2,2)$ and inner partition $(2,2,2)$ avoids $(3,3,2)/(1)$. Its non-nesting rook polynomial $P$ has degree nine. At $t=-3/2$ it satisfies

$$P'(t)^2-P(t)P''(t)=-21991921/256<0.$$

This excludes real-rootedness. The certificate uses rational arithmetic.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact enumeration](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks test every three-row and three-column subboard and compute the polynomial by two methods.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
