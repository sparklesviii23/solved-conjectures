# 291 · Aboulker et al., Conjecture 14 - Poset tournaments with clique number two and unbounded dichromatic number

**Status: Disproved**

Poset tournaments can have tournament clique number two and arbitrarily large dichromatic number.

The [proof](paper.pdf) uses two orders that define a poset. Start with a transitive tournament in one order and reverse the cover edges. In the other order the forward arcs form a transitive relation. Each acyclic class of the tournament induces a bipartite graph in the cover graph.

A result of Chen, Pach, Szegedy and Tardos supplies cover graphs of unbounded chromatic number. The construction uses their two-dimensional posets. The dimension of the resulting witness for the poset tournament can grow.

See the [source question](problem.md) and [LaTeX file](paper.tex).

## Checks

Run `sh verify.sh` here with Python 3 and shasum. With the first order fixed, the check tests all 46,233 choices of a second order on one through eight points. It checks the forward relation, the backedge graph and 234,120 two-edge paths of successive covers.
