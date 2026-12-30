# 290 · Chuet et al., Problem 1 - Palette size for fractional domatic number at least 5/2

**Status: Proved**

Let $q(n)$ be the least common multiplier for a dominating $(5q:2q)$-coloring of all eligible graphs on $n$ vertices. The [proof](paper.pdf) gives an exact recurrence in Section 1. It also shows that $q(n)$ grows in proportion to $\sqrt n$.

$$
\left(\sqrt{2/75}-o(1)\right)\sqrt n
\le q(n)\le
\left(1/\sqrt{24}+o(1)\right)\sqrt n.
$$

The leading constants in the bounds differ. The exact recurrence takes $n^{O(n)}$ time. The proof gives $q(n)=1$ for $5\le n\le17$ and $q(n)\ge2$ for $n\ge35$.

The construction uses signed sets from quadratic residues at the ends of hammocks. Random pairs of colors in blocks of five cover the other original vertices. A counting argument reserves enough space at the subdivision vertices.

## Files and checks

See the [problem file](problem.md) and [proof source](paper.tex). Run `sh verify.sh` here with Python 3.10 or later and shasum. The check tests the small graphs in the reduction, extensions on paths, two families of signed sets and the recurrence at orders five and six.

Run `python3 verify.py 6` to evaluate the recurrence at order six. The program enumerates sparse labelled graphs. Its running time limits it to small orders.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
