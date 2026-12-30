# 323 · Lángi–Wang, Problem 7.1 - Least volume of a symmetric polytope containing an n-vertex polytope

**Status: Proved**

For $d+3\le n\le2d-1$, the paper gives the minimum as a specified real root of integer polynomials. Equation (1) selects that root using only $d$ and $n$. The proof also shows that a polytope with exactly $n$ vertices attains the minimum after volume normalization.

This is an algebraic formula. It does not identify a simple family of minimizing shapes. The matrices in the formula have order $(2k+1)^{dk}$ with $k=n-d$. Even for $d=4$ and $n=7$, that order exceeds 13 billion. The full calculation was not run for these dimensions.

## Files

- [Question and source](problem.md)
- [Written proof and formula](paper.pdf) and [LaTeX source](paper.tex)
- [Reference implementation](formula.py)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3.10 or later and `shasum`. The checks compare two volume decompositions and test the trace signatures. With SymPy 1.14, `python3 formula.py` runs two small root-selection examples. The function `answer(d, n)` specifies the full calculation. Its memory requirements exceed those of a typical computer for the range in the question.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
