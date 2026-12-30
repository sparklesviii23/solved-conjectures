# 98 · Shaiderman, Section 3.4 - Sharp discount rate for zero-sum Markov-chain games

[Problem](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact examples](verify.py)

For each fixed finite irreducible aperiodic transition matrix with at least two states, the worst uniform error is of order $1-\delta$. The two logarithms in the discount parameter can be removed.

For payoffs between zero and one and a fixed number of states, the sharp order is $\min\{1,(1-\delta)t_{\rm mix}\}$. The upper bound has an explicit factor logarithmic in the number of states. The proof does not claim that this factor is necessary as the number of states grows.

The upper bound uses a second chain that the informed player can simulate from past and present observations. For the lower bound, a game with only one action for that player measures total variation from stationarity.

Run **sh verify.sh** with Python 3 to check rational two-state examples. The proof covers arbitrary finite action sets. External review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
