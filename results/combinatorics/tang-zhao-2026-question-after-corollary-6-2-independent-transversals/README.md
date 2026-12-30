# 326 · Tang–Zhao, question after Corollary 6.2 - Counting independent transversals at half the part size

**Status: Partially proved**

Let each of the $r$ parts have $n$ vertices. Suppose each vertex has at most $n/2$ neighbors. An independent transversal selects one vertex per part and contains no edge.

The lower bound $(n/2)^r$ holds in each of two cases.

- Each vertex has neighbors in at most one other part. This part can differ from vertex to vertex.
- In the graph that joins parts with an edge between them, each connected component has at most one cycle.

A more general test uses only the edge counts between parts. A matching polynomial gives the lower bound. Cyclic examples show that no larger constant than $1/2$ works in a bound of the form $(cn)^r$ for all $r$.

The maximum degree assumption alone does not ensure that the test applies. The unrestricted question in Yantao Tang and Yi Zhao, [Number of independent transversals in multipartite graphs](https://arxiv.org/abs/2504.03950v2), remains open in this entry.

## Files and checks

- [Problem](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3.8 or later. The program checks 5,522 edge count patterns, tests 1,200 graphs, and counts the transversals in six cyclic examples. The proof does not depend on these tests.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
