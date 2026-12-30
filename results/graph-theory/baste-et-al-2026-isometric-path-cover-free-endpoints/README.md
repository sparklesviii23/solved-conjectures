# 296 · Baste et al., Section 1 - Isometric Path Cover is fixed-parameter tractable without prescribed endpoints

**Status: Proved**

An algorithm decides if at most $k$ shortest paths cover the vertices of an unweighted graph in time $f(k)n^{O(1)}$. The exponent is independent of $k$. The paths can share vertices.

The [proof](paper.pdf) first finds reference paths in breadth-first layers. The distance comparisons for any source change only a bounded number of times along the layers. A finite automaton checks a cover for given comparisons.

A first-order sentence selects the sources. The proof bounds the grid rank of the ordered structure and applies the [grid rank algorithm](https://perso.ens-lyon.fr/edouard.bonnet/publi/twin-width8.pdf) and the [first-order model checking theorem](https://perso.ens-lyon.fr/edouard.bonnet/publi/twinwidthI.pdf). The parameter dependence can be large.

See the [problem](problem.md) and [LaTeX file](paper.tex).

## Checks

Run `sh verify.sh` here with Python 3 and shasum. The check tests all 772 connected labelled graphs on one through five vertices. It compares distances from the route formulas with breadth-first search and checks the characterization by increasing paths. It does not implement the full model checking algorithm.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
