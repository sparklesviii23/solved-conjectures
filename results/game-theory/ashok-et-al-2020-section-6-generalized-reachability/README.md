# 227 · Ashok et al., Section 6 - Undecidability of exact generalized reachability in stopping stochastic games

**Status: Proved**

Exact threshold feasibility is undecidable. The construction uses eleven absorbing outcomes. Each target is one outcome and each threshold is $1/11$. Under every pair of strategies the game reaches an outcome with probability one.

A finite graph encodes successive configurations of a machine as two streams of symbols. The two streams can agree forever exactly when the machine runs forever. In the game, the thresholds require a uniform outcome distribution. Five coordinates record the two stream values, their squares and their product. This makes it possible to test the squared difference even when a strategy mixes several choices.

The result concerns exact thresholds. It is consistent with approximation to any specified positive error.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact arithmetic checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The checks include a mixture with opposite errors and an equal pair of streams with different word lengths.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
