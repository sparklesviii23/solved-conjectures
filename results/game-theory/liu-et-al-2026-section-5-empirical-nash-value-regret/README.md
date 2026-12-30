# 167 · Liu et al., Section 5 - Square-root empirical Nash-value regret in uninformed Markov games

**Status: Proved**

In a finite episodic game with $K$ episodes, empirical Nash-value regret is at most $\widetilde O(\sqrt K)$ with high probability. The factors outside the logarithms are polynomial in the horizon and the numbers of states and actions. The opponent may adapt to the past and must commit before seeing the learner’s current random choices.

The learner uses the observed states, its own actions and the rewards. The proof compares the visits of candidate policies under one transition model. It uses a minimax argument for each episode and a simultaneous probability bound for all candidate value functions and policies.

A two-action example gives a matching lower bound in the exponent of $K$. The upper bound concerns regret. The decision procedure can be computationally expensive.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder. The checks test the calculations on small games.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
