# 294 · Schwerdtfeger, Section 8 - Treewidth and algebraic frustration dimension

**Status: Proved**

Treewidth has a polynomial upper bound in the algebraic frustration dimension $d$. In particular, bounded frustration dimension implies bounded treewidth.

The [proof](paper.pdf) uses a triangular array of negative edges. The lengths and the vertex weights force every optimal embedding to contain $k$ orthonormal vectors. The array is a minor of a square grid of side $2k-1$.

The [excluded grid theorem of Chuzhoy and Tan](https://home.ttic.edu/~cjulia/papers/GMT-v3-full.pdf) then gives the bound $O((d+2)^9\log^c(d+2))$ for some absolute constant $c$. The proof does not establish a sharp exponent.

See the [problem](problem.md) and [LaTeX file](paper.tex).

## Checks

Run `sh verify.sh` here with Python 3 and shasum. The check constructs the grid minor models for $k=2$ through $40$. It verifies 11,479 norm equations and 31,980 signed edges with integer arithmetic.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
