# 118 · Cruz-Zamorano, Question 3.15 - Planar domains with prescribed Hardy and Bergman numbers

**Status: Proved**

For every pair $0\le p\le q\le\infty$, a proper plane domain has Hardy number $p$ and Bergman number $q$. The Bergman number here is the supremum over weights for each map, followed by the infimum over maps.

The construction uses annuli of increasing width in logarithmic coordinates. A sector in part of each annulus restricts both numbers. A finite set of points in another part changes the hyperbolic distance but has zero harmonic measure. These two parts set the two numbers separately.

- [Question and definitions](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks cover block lengths and bounds for the rectangle series. The proof gives the limits and the cases with an infinite parameter.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
