# 197 · Gorzkowska and Kwaśny, Conjecture 10 - Distinguishing adjacent vertices by ordering properly colored edges

**Status: Proved**

For a fixed proper edge coloring of a connected simple graph, the only obstructions are a single edge and a cycle with two alternating colors. Every other case has a total edge order that gives different color sequences at adjacent vertices.

The construction removes a color class and orders the remaining components. It then inserts the removed edges. On certain cycles, one selected vertex receives its new edge between the two cycle edges. A final step orders paths of degree-two vertices.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Order construction and checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
