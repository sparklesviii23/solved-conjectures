# 300 · Cambie et al., Conjecture 36 - Independent set deletion in k-connected graphs of treewidth k

**Status: Disproved**

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Check](verify.py)

Can an independent set be deleted from each $k$-connected graph of treewidth $k$ so that the remaining graph is $(k-1)$-connected and has treewidth at most $k-1$?

For every $k\ge3$, a counterexample has $(k+1)^2$ vertices. Start with a clique of order $k+1$ and attach a complete bipartite graph at each vertex. After any independent deletion, a vertex has degree at most $k-2$ or a clique minor of order $k+1$ remains.

The cases $k=1$ and $k=2$ are affirmative, as explained in the source.

Run `sh verify.sh` here with Python 3. It checks the decompositions, connectivity and all 62,874 independent sets in the examples for $k=3,4$. The proof covers all $k\ge3$. Independent review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
