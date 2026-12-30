# 319 · Godefroy, Problem (2) - Unique and strongly unique isometric preduals of real Banach spaces

**Status: Disproved**

A real dual Banach space can have exactly two concrete isometric preduals. In this example a linear isometry exchanges them. The predual is unique up to linear isometry, but the two copies give different weak-star topologies.

The example uses a countable $\ell_1$ space and a nonseparable Hilbert space. The norm on the sum controls which convex sets must be weak-star compact. The limits of the rows and diagonals of a double sequence then exclude every other predual.

## Files

- [Question, definitions and sources](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3.10 or later and `shasum`. The script checks the unit ball construction in finite dimensions and the coefficient identities on a rational grid. The proof of the classification of all preduals is in the paper.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
