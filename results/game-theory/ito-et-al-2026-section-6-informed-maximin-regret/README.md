# 174 · Ito et al., Section 6 - Geometry of informed pure-strategy maximin regret in bilinear games

**Status: Proved**

For a finite game, the feasible payoff tables form a linear section of a cube. A recursion on weighted lists of these tables gives matching upper and lower bounds for any proposed set of regret guarantees. The same learner must meet all the guarantees. The test also gives the smallest bound at a chosen table when the bounds elsewhere are fixed.

A separate bound uses the rank of the action-pair features. At fixed rank and positive gap, it grows as $O(\log T)$. With one opponent action, the proof gives the optimal asymptotic information allocation for the bounded-reward linear bandit, including ties.

The exact general answer is a finite-horizon tradeoff. Its computation can be expensive. The one-column asymptotic formula uses binary relative entropy because the model allows any bounded reward law with the specified conditional mean.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact examples](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
