# 82 · Complete pivoting growth for simple random butterfly matrices

**Peca-Medlin · Gaussian elimination, Kronecker products and the Cauchy distribution**

[Question](problem.md) · [Written proof](paper.pdf) · [Source file](paper.tex) · [Exact checks](verify.py)

For a Kronecker product of independent uniform planar rotations, the growth factor has the proposed product distribution. This holds for every rule for breaking pivot ties, with probability one.

After normalization, the factor with the largest folded tangent determines the next pair of pivots. Removing that pair gives a smaller complete-pivoting calculation. This proof assumes exact arithmetic and the simple scalar butterfly model. It does not cover butterflies with independent angles at every node.

Run **sh verify.sh** with Python 3 to check every maximum-pivot choice in small rational examples. The proof uses no computed values. External review is pending. No claim of priority is made.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
