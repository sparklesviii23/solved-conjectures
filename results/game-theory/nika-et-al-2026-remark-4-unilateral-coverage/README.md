# 169 · Nika et al., Remark 4 - Sharp corruption dependence for the Nash gap under unilateral coverage

**Status: Proved**

Under unilateral coverage of the features in the Bradley–Terry model, the worst-case corruption term has order $\sqrt{\epsilon}$. This holds even with two players, one state and one decision. A rare action carries information about which action is best. A limited number of tuple replacements can remove this information.

The proof gives a separate upper bound for sampling error. It specifies the dependence on the horizon, feature dimension, number of states and coverage constants. The estimator can require substantial computation.

The definition of a trajectory feature matters. If coverage only tests a sum of features and the reward coefficients can change at each stage, even clean comparisons can leave a constant Nash gap.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
