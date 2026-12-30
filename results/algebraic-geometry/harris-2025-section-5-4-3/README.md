# 123 · Harris, Section 5.4.3 - Sums of squares with a Gram matrix in one Schur component

**Status: Proved**

For a real form of degree $2d$, the paper gives a necessary and sufficient test for a positive semidefinite Gram matrix of the form $G[p]+A$ with $A\in N_j$.

The test pairs the input with sums of squares whose binary restrictions satisfy one explicit identity of order $2j$. A negative pairing certifies exclusion. A rank bound limits the number of squares in the test. The paper also gives a criterion on decompositions of the input and a version with fixed linear inequalities in its coefficients.

Under the normalized coefficient pairing, the dual cone permits exactly the complementary set of kernel components. For degrees eight and ten the two individual cones are therefore dual to each other.

- [Question and conventions](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks cover the alternating sums, an example with a unique Gram matrix, and the dimensions used in the rank bound.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
