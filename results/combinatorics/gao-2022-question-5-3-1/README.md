# 121 · Gao, Question 5.3.1 - Self-dual Bruhat intervals and Billey–Postnikov pattern avoidance

**Status: Disproved**

In type $D_5$, the signed permutation $(3,4,-1,5,-2)$ has a self-dual lower interval in strong Bruhat order. Its restriction to coordinates $1,3,4,5$ in type $D_4$ is $(3,-1,4,-2)$. The lower interval of this pattern is not self-dual.

A class defined by avoiding Billey–Postnikov patterns must be closed under restriction. This example rules out that description across finite Weyl groups.

- [Question and source](problem.md)
- [Written proof with the permutation certificate](paper.pdf) and [LaTeX source](paper.tex)
- [Certificate verifier](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The finite verification is part of the proof. It uses only Python's standard library. It checks all 621 covers of the larger interval and the degree obstruction in the smaller one.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
