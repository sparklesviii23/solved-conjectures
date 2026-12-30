# 289 · Chuet et al., Problem 2 - Domatic number for graphs of clique-width at most three

**Status: Proved**

Every graph of clique-width at most three has a vertex coloring with $p$ colors in which each vertex of degree greater than $(p-1)(10p+4)$ sees all $p$ colors among its neighbors.

Thus the total domatic number grows at least as a constant times the square root of the minimum degree. The same bound holds for the domatic number. This covers distance-hereditary graphs.

The [four-label construction](../chuet-et-al-2026-problem-2-domatic-number-clique-width/README.md) shows that the bound on clique-width is sharp. The class in Problem 2 is DOM-bounded for $t=3$ and fails to be DOM-bounded for every $t\ge 4$.

## Proof and checks

The [proof](paper.pdf) reads a three-label expression from the root to the leaves. It records the colors already seen by each class. A rule for choosing vertices limits the number of repeated colors around a vertex whose neighborhood lacks a color.

See the [problem file](problem.md) and [proof source](paper.tex). Run `sh verify.sh` here with Python 3 and shasum. The check constructs 30 three-label expressions. It tests the coloring procedure for two through five colors on each expression.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
