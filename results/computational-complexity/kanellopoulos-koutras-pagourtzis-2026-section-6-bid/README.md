# 114 · Kanellopoulos–Koutras–Pagourtzis, Section 6 - Pathwidth hardness of exact BID class probability

**Status: Proved**

Exact class probability for independent blocks is #W[1]-hard under fixed-parameter Turing reductions. The result holds for the pathwidth and the treewidth of the block–type support graph.

An algorithm with running time $f(w)N^{O(1)}$ for either width would count $k$-cliques in fixed-parameter time. The hardness result is unconditional. The conclusion that no such algorithm exists uses the usual separation assumption in parameterized counting.

The construction uses dyadic probabilities and at most six possible types per block. All interactions come from the requested totals. No extra compatibility constraints are needed.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks cover the interpolation identity and the cycle of count constraints used to enforce consistent choices.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
