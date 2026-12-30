# 92 · Zhang et al., Appendix E - Welfare maximization over anonymous linear correlated equilibria

[Problem](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact examples](verify.py)

The question follows Proposition E.4 in *Expected Variational Inequalities*. It concerns a distribution over **mixed profiles**. Each player can change strategy with a linear map of the full profile.

| Players | Complexity of maximizing expected social welfare |
| --- | --- |
| 1 | Choose an action with maximum payoff. |
| 2 | An inverse-polynomial additive error is NP-hard to achieve. |
| 3 | Even a fixed positive additive error is NP-hard to achieve. |
| 4 or more, fixed | The exact threshold problem is complete for the existential theory of the reals. Even a fixed positive additive error is hard for this class. |

These bounds hold for payoffs in the interval from zero to one. The proof gives an explicit algorithm for the value at any requested precision. The exact threshold problem belongs to the existential theory of the reals in all cases. For two and three players, the upper and lower bounds do not give a complete classification.

Run **sh verify.sh** with Python 3 to check the small graph examples and polynomial identities. These checks do not certify the reductions. External review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
