# 272 · Kościuszko, Problem 3 - Exact finite minima for arithmetic progressions in midpoint colorings

**Status: Proved**

For one color the minimum is asymptotic to $\sqrt N$.
The exact formula compares a term for intervals with one term for each odd prime below $N$.
It follows from the fact that a set closed under integral midpoints is an arithmetic progression of odd step if it has at least two elements.

For general $k$, Theorem 1 gives an exact finite formula.
It separates odd and even positions and counts covers by independent sets.
The time bound for all color counts at a fixed $N$ is $6^{N/2}$ times a polynomial in $N$.
The sharp asymptotic growth rate for fixed $k\ge2$ remains open in this analysis.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Calculator and checks](verify.py) and [record](verification.txt)

Run `python3 verify.py 1000 1` here to obtain 33.
Run `python3 verify.py 12 3` for a small example with several colors.
The general calculation is exponential.
Run `sh verify.sh` to compare the formula with direct partition enumeration and check the one-color formula through $N=69$.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
