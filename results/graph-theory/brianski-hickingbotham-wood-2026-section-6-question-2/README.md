# 262 · Briański, Hickingbotham and Wood, Section 6, Question 2 - Three colors do not bound clustering in triangle-free 7-apex graphs

**Status: Disproved**

For each positive integer $c$, there is a triangle-free graph with the following properties.

- The deletion of seven vertices leaves a planar graph.
- Each coloring with three colors has a monochromatic component with more than $c$ vertices.

The construction uses a planar graph that needs three colors for the specified bound.
Three of the seven extra vertices must have the same color.
One copy of the planar graph must then use only the other two colors.
This gives a contradiction.

The result gives a counterexample at Euler genus zero and seven extra vertices.
The least possible number of extra vertices is not determined here.

## Files

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite check](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 and shasum.
The check covers two small planar graphs and all colorings of the seven extra vertices.
The proof treats every positive integer $c$.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
