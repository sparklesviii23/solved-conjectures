# 135 · Li–Wang–Guo, Conjecture 2 - Laplacian spectral radius with a fixed induced subgraph

**Status: Proved**

Let $H$ be a nonempty induced subgraph of a finite simple graph $G$. Set $t=|E(G)|-|E(H)|$. For some vertex $v$ of $H$, attaching $t$ leaves at $v$ gives a graph with Laplacian spectral radius at least that of $G$.

The proof uses an oriented incidence matrix. The internal edge weights stay fixed. All new pendant edges can be oriented so that their contributions have the same sign as the largest internal imbalance in absolute value.

- [Conjecture and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Integer checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks compare the incidence norms on all labeled graphs through five vertices for selected edge weights. The proof covers all real weights and graph sizes.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
