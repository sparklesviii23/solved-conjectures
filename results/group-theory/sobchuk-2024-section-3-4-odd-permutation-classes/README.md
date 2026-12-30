# 104 · Sobchuk, Section 3.4 - Equal partitions of odd permutations into conjugacy classes

**Status: Proved**

For $n\ge 2$, the odd permutations in $S_n$ split into two equal sets of whole conjugacy classes exactly when $n\notin\{2,3,6\}$. Each set then has $n!/4$ elements.

Mariia Sobchuk asked this question after Corollary 3.4.2 of *Algebraic Approach to Quantum Isomorphisms* (2024). The thesis checked $3\le n\le 10$. The question concerns the size of each set of permutations. The two sets can contain different numbers of classes.

The proof groups cycles by the power of two in each length. An exact computation establishes the finite cases through 219. For larger groups, a cycle longer than half the degree identifies a unique part of the permutation. The induction combines choices on the remaining letters.

The finite computation is part of the proof. The separate question on quantum isomorphism of the Cayley graphs remains outside this result.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact computation](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh** with Python 3 and shasum. The computation uses only the Python standard library.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
