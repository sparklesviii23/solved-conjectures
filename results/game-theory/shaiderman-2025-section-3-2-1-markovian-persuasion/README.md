# 108 · Shaiderman, Section 3.2.1 - Equality of the two Markovian persuasion values

**Status: Proved**

The two values cannot first become equal at an interior discount. Equality at one discount below one implies equality at every discount below one.

The criterion uses only the sender payoff. At each belief, compare the payoff with the expected payoff from revealing the current state. If revelation gives at least as much at every belief, it is optimal for all priors. Otherwise the value gap is strictly positive at every discount below one.

The proof also gives a sharp lower bound for the gap in terms of the one-stage persuasion problem.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact examples](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The check covers two-state chains whose next state has the same law from either state.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
