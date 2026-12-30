# 301 · López-Pérez and Rueda Zoca, Question 3 - A strongly regular Banach space with radius-one weakly open sets

**Status: Proved**

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Finite checks](verify.py)

The answer is yes. A separable real Banach space with separable dual has both strong regularity and the r-big weak open property. Every nonempty relatively weakly open subset of its closed unit ball has radius one. The center in the definition of radius may be any vector in the space.

The construction uses a norm on a tree. It measures the size of a vector on each finite set of pairwise incomparable nodes. Two nonnegative functions then bound the vector from above and below. An extension to a new level keeps the vector in the unit ball and gives the exact radius. A separate argument proves strong regularity.

Question 2 asks for a renorming of every space that fails the convex point of continuity property. This example does not settle that question.

Run `sh verify.sh` here with Python 3 to check the finite tree estimates. The proof of the infinite-dimensional result uses no numerical tests. Independent review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
