# 215 · Karmakar et al., Section 5, second conjecture - Draw probabilities in the weighted-tree percolation game at threshold 3

**Status: Proved**

For every offspring law and every edge-weight distribution in the model, $d_{1,2}\ge d_{2,1}$ when the winning capital is 3. The first index gives the capital of the player who moves first.

The offspring generating function is convex. Two comparisons of its slopes show what would happen if $d_{1,2}<d_{2,1}$. When both nonzero edge weights have positive probability, the product $d_{1,1}d_{2,2}$ would have to be at most $d_{1,2}^2$ and at least $d_{2,1}^2$. The proof treats zero probabilities separately. It requires no finite mean.

- [Question and game rules](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The checks cover finite sets of inputs to the inequalities. The proof covers all offspring laws in the question.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
