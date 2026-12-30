# 302 · López-Pérez and Rueda Zoca, Question 2 - Renorming spaces that fail CPCP so weakly open sets have radius one

**Status: Proved**

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Finite checks](verify.py)

A real Banach space fails the convex point of continuity property (CPCP) if and only if it admits an equivalent norm with the r-big weak open property. In this norm, every nonempty relatively weakly open subset of the closed unit ball has radius one. The space need not be separable.

Finite trees supply points in prescribed weak neighborhoods. Averages of linear functionals along the paths define the inequalities for the new unit ball. A weak-star limit permits the center of the covering ball to lie anywhere in the space.

Run `sh verify.sh` here with Python 3. It tests the estimates on binary trees and checks the scalar inequality for the first place at which two paths differ. The general proof is analytical. Independent review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
