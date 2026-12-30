# 80 · Optimal disagreement bounds for multiple random variables

**Angel–Spinka · Pairwise optimal coupling and total variation distance**

[Question](problem.md) · [Written proof](paper.pdf) · [Source file](paper.tex) · [Exact checks](verify.py)

Every universal disagreement bound satisfies

$$f(t)\geq\frac{2t}{1+t}\qquad(0\leq t\leq1).$$

The result needs no monotonicity or continuity. The proof uses uniform laws on subsets of a finite set. A common extra outcome makes the distance exactly $t$. A spectral estimate controls how often a coupling can select the same element from two subsets with a prescribed intersection size.

Run **sh verify.sh** with Python 3. The program checks small instances of the intersection operator and the selection bound. The proof uses no computed values. External review is pending. No claim of priority is made.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
