# 305 · Kashima, Conjecture 6.6 - Odd coloring of k-trees with k + 2 colors

**Status: Proved**

[Problem and source](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Coloring routine and checks](verify.py)

Every finite $k$-tree has a proper coloring with at most $k+2$ colors in which each vertex of positive degree sees some color an odd number of times.

The proof treats $k\ge4$ by induction. It orders the steps at which a branch loses contact with the vertices of its boundary. If a fixed exterior coloring prevents an extension, the neighborhood parities must give a permutation of the boundary colors. Two branches can be colored together to avoid this obstruction.

A direct argument covers trees. For $k=2$ and $k=3$, the proof uses Theorems 6.4 and 6.5 in Masaki Kashima’s thesis.

## Checks

Run `sh verify.sh` here with Python 3. The routine checks the resulting colors on 960 graphs for $4\le k\le9$. It also checks finite cases of the ordering and permutation arguments.

The written proof covers all finite sizes. The checks are examples and finite tests. Independent review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
