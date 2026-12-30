# 280 · Berlow and Hou, Open Question 5.3 - Coordinate two-colorings do not imply a Borel polychromatic coloring of grid cubes

**Status: Proved**

[Problem and source](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Finite checks](verify.py)

The answer is yes in every dimension $d\ge 3$. The full cube coloring implies the coordinate colorings. A free action on a circle times $d-1$ bits shows that the converse fails.

The first $d-2$ bits give coordinate colorings that are invariant in all other directions. The last two directions share one bit. Irrational translations on the circle make the action free. A Fourier calculation shows that even a measurable coloring cannot use each of $2^d$ colors exactly once per cube.

Run **sh verify.sh** with Python 3 to check the finite quotient and face counts in small dimensions. The proof covers all dimensions in the question. External review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
