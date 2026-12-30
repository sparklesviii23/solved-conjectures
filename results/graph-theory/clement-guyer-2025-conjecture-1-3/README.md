# 231 · Clément and Guyer, Conjecture 1.3 - A planar counterexample to the Fibonacci bound for monotone paths in cubic graphs

**Status: Disproved**

A planar three-edge-connected cubic graph on 182 vertices has an acyclic orientation with one source and one sink. The number of directed paths from source to sink exceeds the proposed bound by 565,388,320,374,682,904.

| Quantity | Value |
| --- | ---: |
| Path count | 12,765,548,735,496,559,643 |
| Proposed limit $F_{93}+1$ | 12,200,160,415,121,876,739 |

The construction adds a matching to an ordered cycle. The crossing graph of the matching is a tree. This proves planarity and excludes cuts of two edges. Each repeated pair of blocks gives at least 81 choices for nine new matching edges. The ratio of the path count to the proposed limit grows without bound.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Directed edge list](edges.csv)
- [Independent count and connectivity check](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The program reads the edge list, counts the paths and tests all 37,128 pairs of edge deletions. It also checks the two classes of chords used in the planar drawing.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
