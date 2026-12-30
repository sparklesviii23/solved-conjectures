# 132 · Árnadóttir, Section 7.2 - Faster perfect state transfer on normal Cayley graphs with cyclic Sylow 2-subgroups

**Status: Disproved**

For every odd prime $p$, a connected normal Cayley graph on $4p^3$ vertices has a cyclic Sylow 2-subgroup of order four and least perfect transfer time $\pi/(2p)$. In particular, the graph for $p=3$ has 108 vertices, degree 41 and first transfer time $\pi/6$.

The proof counts products of involutions in a quotient. This gives the eigenvalue phases on functions constant on each pair of vertices. The complementary space determines which vertex can receive the state.

- [Conjecture and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks use group multiplication and integer convolution. No numerical matrix exponential is needed.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
