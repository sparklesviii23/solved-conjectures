# 94 · Garg–Tyson, Question 6.2 - Invariance of Nagata dimension under quasiregular maps

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Finite checks](verify.py)

A nonconstant quasiregular map preserves the Nagata dimension of a set whose closure is compact in the domain.

The proof first relates Nagata dimension to the covering dimensions of limits of rescaled pieces. Near a branch point, a small ball in the image can have several inverse components. The proof rescales these components separately and uses a normal-family theorem of Martio, Srebro and Väisälä.

The nonconstant hypothesis matters. A constant map sends a line segment to a point.

Run **sh verify.sh** with Python 3 to check finite examples of the cover construction. The general argument is in the written proof. External review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
