# 291 · Aboulker et al., Conjecture 14 - Poset tournaments with clique number two and unbounded dichromatic number

**Status: Disproved**

Poset tournaments can have tournament clique number two and arbitrarily large dichromatic number.

The [proof](paper.pdf) uses two orders that define a poset. Start with a transitive tournament in one order and reverse the cover edges. In the other order the forward arcs form a transitive relation. Each acyclic class of the tournament induces a bipartite graph in the cover graph.

A result of Chen, Pach, Szegedy and Tardos supplies cover graphs of unbounded chromatic number. The construction uses their two-dimensional posets. The dimension of the resulting witness for the poset tournament can grow.

See the [source question](problem.md) and [LaTeX file](paper.tex).

## Checks

Run `sh verify.sh` here with Python 3 and shasum. With the first order fixed, the check tests all 46,233 choices of a second order on one through eight points. It checks the forward relation, the backedge graph and 234,120 two-edge paths of successive covers.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
