# 222 · Finn and Stauffer, Introduction - Failure of survival monotonicity in first passage percolation with conversion

**Status: Disproved**

On one infinite connected graph of bounded degree, the survival probability of type 1 is below $0.01$ at a specified pair of rates. Increasing either the type-2 spread rate or the conversion rate, with the other rate fixed, raises the probability above $0.99$.

Two finite paths lead to the root of an infinite binary tree. At the smaller rates, type 1 takes a short path that leads to rapid conversion near the tree. At either higher rate, conversion usually blocks this path near its start. Type 1 then has time to reach the tree by the longer path.

The graph has vertices of large finite degree. This counterexample concerns general infinite connected graphs. It leaves the question for lattices and regular trees separate.

- [Question, model and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact bounds](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The check uses rational upper bounds for the error probabilities. It requires no simulation of the graph.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
