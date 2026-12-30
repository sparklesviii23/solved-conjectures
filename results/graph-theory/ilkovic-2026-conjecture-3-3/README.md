# 232 · Iľkovič, Conjecture 3.3 - Maximum sum of squared outdegrees in digraphs with no regular tournament on five vertices

**Status: Proved**

For every positive integer $n$, the balanced complete four-partite digraph $T_4(n)$ attains the maximum. All pairs in different parts have both arcs. Each part is independent.

If the four part sizes are $n_1,n_2,n_3,n_4$, the maximum is
$$
\sum_{i=1}^4 n_i(n-n_i)^2.
$$

The forbidden subdigraph is the regular tournament $\mathrm{Reg}_5$. Extra reverse arcs are allowed in a copy. The proof bounds the sums of the largest outdegrees. It treats four large classes with all pairs of opposite arcs separately.

The proof includes finite integer bounds. Run `sh verify.sh` here to check those bounds and the local tournament tests.

[Question and source](problem.md) · [Written proof](paper.pdf) · [LaTeX](paper.tex) · [Check](verify.py) · [Output](verification.txt)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
