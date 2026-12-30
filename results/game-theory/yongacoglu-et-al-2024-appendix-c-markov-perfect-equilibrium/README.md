# 102 · Yongacoglu et al., Appendix C - Paths to stationary Markov-perfect equilibrium with frozen best responders

**Status: Solved**

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact example](verify.py)

Every initial stationary randomized profile in a finite discounted Markov game has a path of at most $n$ changes to a stationary Markov-perfect equilibrium. Here $n$ is the number of players. At each change, every player who already has a best response from all states keeps the entire policy.

Along a line of policies, a one-step advantage is a rational function. A suitable perturbation can let one more player change policy while keeping all previously dissatisfied players free. The last move uses an equilibrium of the game with the other policies fixed.

The proof concerns exact best responses. The positive-tolerance question in Section 4 has a different hypothesis.

Run **sh verify.sh** with Python 3 to check the Bellman equations and all changes in a three-player example. External review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
