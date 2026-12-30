# 224 · Zhang et al., Section 6 - A quadratic lower bound for direct steering to a correlated equilibrium with payments

**Status: Proved**

Direct steering can require at least a constant times $M^2/\varepsilon^2$ rounds. Here $M$ is the number of joint actions. The example uses binary actions, a known principal utility, and a constant regret bound coefficient.

One profile of the other agents makes the first agent willing to take the action that benefits the principal. Until enough probability goes to that profile, the agents can behave as in a reference game. Their regret stays within the allowed bound. This holds even if the principal sees the full mixed strategies.

The bound applies to the worst case over the allowed learning rules. It does not give a matching upper bound or a rate for a specified learning algorithm.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The checks cover the regret calculation and the count of profiles that exceed the exposure threshold.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
