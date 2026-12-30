# 233 · Grippo et al., Conjecture 5.1 - Cycles maximize the number of perfect edge dominating sets in connected graphs

**Status: Proved**

For a connected simple graph on $n\ge 3$ vertices, the number of perfect edge dominating sets is at most the number for the cycle $C_n$.

The maximum starts with $4,5,6$ at orders $3,4,5$. For $n\ge 6$, it is the sum of the maxima at $n-1$ and $n-3$.

The proof uses the tree bound of Grippo, Lin, Moyano and Vera. For a graph with a cycle, it counts extensions of a coloring of a shortest cycle. It allows components outside this cycle to have several points of attachment.

Run `sh verify.sh` here to check the finite matrix inequalities. The script also compares the bound with direct counts on small connected graphs.

[Question and source](problem.md) · [Written proof](paper.pdf) · [LaTeX](paper.tex) · [Check](verify.py) · [Output](verification.txt)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
