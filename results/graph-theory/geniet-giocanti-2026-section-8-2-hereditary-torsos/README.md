# 297 · Geniet and Giocanti, Section 8.2 - Hereditary torso classes and the basis number of a graph

**Status: Disproved**

Connected graphs can have unbounded basis number even when the adhesion is two and all torsos are complete bipartite. This hereditary class has basis number at most four.

The [proof](paper.pdf) adds one pendant vertex for each missing cross pair of a bipartite graph. No cycle changes. The intersections with the leaf bags complete the root torso to a complete bipartite graph.

The example uses the ordinary tree-decomposition in Theorem 1.6. It fails the additional condition called sanity in Section 2.3. In each leaf, one vertex of the adhesion has no neighbor in the margin. The variant with that extra condition remains open here.

See the [question](problem.md) and [LaTeX file](paper.tex).

## Checks

Run `sh verify.sh` here with Python 3 and shasum. The check verifies square bases in 256 complete bipartite graphs. It tests the construction on all 1,795 connected bipartite graphs on fixed sides of size three and four.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
