# 195 · Casselgren and Eriksson, Problem 4.4 - A planar graph with coloring parameters (3, 3, 4)

**Status: Proved**

A planar graph on 37 vertices has separation choosability 3, adaptable choosability 3, and single conflict chromatic number 4.

The proof reduces six lists to two choices each. The remaining constraints act on four main vertices. In an adaptable coloring, a direct edge can forbid two equal colors. A path through a vertex with two choices can forbid only a pair of different colors. This distinction permits a coloring.

A separate assignment of single conflicts excludes every coloring with three choices at each vertex.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Graph and constraint checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
