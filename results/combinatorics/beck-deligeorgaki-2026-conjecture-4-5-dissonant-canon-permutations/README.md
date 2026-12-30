# 308 · Beck and Deligeorgaki, Conjecture 4.5 - Gamma-positivity for dissonant canon permutations

**Status: Proved**

For all positive $m,n$, every allowed deletion of horizontal covers gives a descent polynomial with nonnegative integer gamma coefficients. The expansion has parameter $m(n-1)$.

For example, take two rows and three columns. Keep the first horizontal cover in row one and delete the second. The gamma coefficients are **1, 10, 4**.

## Proof

A walk on a tree records the ascents and descents of a permutation. The proof assigns a tree vertex to each grid cell. It then uses matrices indexed by order ideals to count the linear extensions.

Each edge of the tree has two possible directions. The proof averages over the two directions of one edge at a time. Every occurrence of an edge uses the same direction. Grouping the terms between occurrences gives nonnegative coefficients.

## Source and checks

- [Problem statement](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)
- Matthias Beck and Danai Deligeorgaki, [Canon permutation posets](https://arxiv.org/abs/2410.03245v3), Conjecture 4.5

Run `sh verify.sh` here with Python 3.10 or later. It compares direct enumeration with the tree calculation on 45 grids. It also checks comparison words and the joint average for repeated occurrences of an edge. The general assertion depends on the written proof. Independent review is welcome.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
