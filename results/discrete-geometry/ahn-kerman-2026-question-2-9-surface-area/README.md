# 223 · Ahn and Kerman, Question 2.9 - Counterexample to the surface-area bound for the first Ekeland–Hofer capacity

**Status: Disproved**

In dimension 24 there is a convex body whose first Ekeland–Hofer capacity exceeds the proposed power of its normalized surface area. The normalization gives the Euclidean unit ball capacity one.

The construction uses six copies of the four-dimensional Haim-Kislev–Ostrover pentagon example. Take the square root of the sum of the squared gauges as the new gauge. The capacity stays fixed. The normalized volumes multiply, and a common inscribed ball gives an upper bound on the surface area.

This resolves the surface-area version after Question 2.9. The broader question about other quermassintegrals is separate.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Rational comparison](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The calculation checks the strict inequality using the published pentagon ratio.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
