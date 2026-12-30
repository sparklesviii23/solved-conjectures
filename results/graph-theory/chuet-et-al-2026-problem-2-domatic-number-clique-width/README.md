# 288 · Chuet et al., Problem 2 - Domatic number at bounded clique-width

**Status: Disproved**

For every positive integer $s$, a graph of clique-width at most four has minimum degree exactly $s$ and domatic number at most three. Its total domatic number is one.

This gives a negative answer to the proposed bound for every fixed $t\ge 4$. For $t=3$, [entry 289](../chuet-et-al-2026-problem-2-domatic-number-three-labels/README.md) proves a lower bound that grows with the minimum degree.

The [proof](paper.pdf) gives a four-label expression. A binary tree records the choices in a two-coloring. One branch always ends at vertices whose open neighborhoods are monochromatic. Grouping four colors in pairs then rules out a dominating four-coloring.

See the [problem file](problem.md) and [proof source](paper.tex).

## Checks

Run `sh verify.sh` here with Python 3 and shasum. The check constructs the graphs for $1\le s\le 6$. It compares all terminal neighborhoods with the tree description and tests all 524,322 binary colorings of internal vertices for $1\le s\le 3$.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
