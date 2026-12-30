# 324 · Hou–Zhao, Conjecture 5.10 - Third-order sum-freedom of Welch power functions

**Status: Proved**

For each odd $n=2m+1\ge 7$, the Welch function $x\mapsto x^{2^m+3}$ on $\mathbb F_{2^n}$ has a three-dimensional binary subspace with sum zero. Thus the function is not third-order sum-free.

There are exactly $(2^n+1-3K(1))/24$ such linear subspaces that contain 1. Here $K(1)$ is the binary Kloosterman sum defined in the proof. Two trace tests give the count. A second-moment bound shows that the count is positive.

The result proves Conjecture 5.10 in Xiang-dong Hou and Shujun Zhao, [Further Results on Sum-Freedom of Binary and q-ary Functions](https://arxiv.org/abs/2609.31489v1). Conjecture 5.11 asks for a classification of all cubic power functions. That question remains open in this entry.

## Files

- [Problem and definitions](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3. The check compares the formula with direct counts through degree 17. It also checks all 680 exponent pairs in Conjecture 5.11 for degrees 3 through 17. The proof of Conjecture 5.10 is independent of these checks.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
