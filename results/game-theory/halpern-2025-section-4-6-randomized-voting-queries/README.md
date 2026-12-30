# 273 · Daniel Halpern, Section 4.6 - Optimal randomized subset queries for positional voting rules

**Status: Proved**

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact checks](verify.py)

How often can a voting algorithm find a winner if it sees only the ranking distribution on each group it queries? For the unrestricted query model, the answer depends on the scoring rule only through its polynomial degree.

The proof replaces the unknown distribution on rankings with a list of candidate scores. It specifies which sums of scores the algorithm can use. Equation (3) gives the exact success probability as a limit of finite rational calculations. The formula has no general error bound for a finite truncation.

The first useful query budget has a simple test. If no sequence of queries can separate the candidates into two groups, the best probability is $1/m$. If two groups are possible and three are impossible, it is $1/(m-1)$.

For Borda voting with four candidates and five pair queries, the best probability is $2/3$. If the algorithm must fix all five queries in advance, the best probability is $7/12$.

Run **sh verify.sh** with Python 3 to check the comparison bound through ten candidates and selected small query trees. The checks are separate from the proof. External review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
