# 98 · Shaiderman, Section 3.4 - Sharp discount rate for zero-sum Markov-chain games

[Problem](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact examples](verify.py)

For each fixed finite irreducible aperiodic transition matrix with at least two states, the worst uniform error is of order $1-\delta$. The two logarithms in the discount parameter can be removed.

For payoffs between zero and one and a fixed number of states, the sharp order is $\min\{1,(1-\delta)t_{\rm mix}\}$. The upper bound has an explicit factor logarithmic in the number of states. The proof does not claim that this factor is necessary as the number of states grows.

The upper bound uses a second chain that the informed player can simulate from past and present observations. For the lower bound, a game with only one action for that player measures total variation from stationarity.

Run **sh verify.sh** with Python 3 to check rational two-state examples. The proof covers arbitrary finite action sets. External review is pending.
