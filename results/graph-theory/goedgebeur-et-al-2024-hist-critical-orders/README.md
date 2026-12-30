# 237 · Goedgebeur et al., Section 3.4 - HIST-critical graphs of orders 26, 30, 34, 38, 45, 48 and 52

**Status: Proved**

All seven orders admit a HIST-critical graph. Each graph has no spanning tree without a vertex of degree two. After the deletion of any one vertex, such a spanning tree exists.

The construction uses the cyclic identification of fragments from Goedgebeur, Noguchi, Renders and Zamfirescu. The eight-vertex fragment is their first example. Two more fragments have 16 and 20 vertices.

| Vertices | Edges | Fragment orders |
| ---: | ---: | --- |
| 26 | 39 | 8, 20 |
| 30 | 46 | 16, 16 |
| 34 | 52 | 16, 20 |
| 38 | 58 | 20, 20 |
| 45 | 69 | 16, 16, 16 |
| 48 | 72 | 8, 8, 16, 20 |
| 52 | 79 | 8, 16, 16, 16 |

The [edge lists](edges.csv) use vertex labels from zero to one less than the graph order. Run `sh verify.sh` here to check the fragments, compare the edge lists and verify all 273 vertex deletion trees.

[Question and source](problem.md) · [Written proof](paper.pdf) · [LaTeX](paper.tex) · [Check](verify.py) · [Output](verification.txt)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
