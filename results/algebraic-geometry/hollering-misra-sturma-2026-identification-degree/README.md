# 127 · Hollering–Misra–Sturma, Section 8 - Worst-case identification degree of acyclic mixed graphs

**Status: Proved**

For rationally identifiable acyclic mixed graphs on $n$ vertices, the largest identification degree grows as $2^{\Theta(n^2)}$. For bow-free graphs the largest degree grows as $\Theta(n)$. A bow means that the same pair carries a directed edge and a bidirected edge.

The degree counts the whole polynomial identity that identifies a parameter. Each step may use the observed covariance entries and parameters already identified. The lower bound applies to every order.

The construction uses four groups of vertices. Removing one covariance constraint gives at least $2^{g^2}$ possible parameter choices on $12g-4$ vertices. Restoring the constraint identifies the parameters, but separates those choices by distinct hyperplanes. Their intersections force the large degree.

- [Question and conventions](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks cover the limiting systems, their Jacobians, and the rank-loss estimates in small dimensions. The generic and asymptotic statements follow from the written proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
