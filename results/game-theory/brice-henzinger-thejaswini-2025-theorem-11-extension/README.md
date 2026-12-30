# 151 · Brice–Henzinger–Thejaswini, conjecture after Theorem 11 - Pure entropic risk-sensitive equilibria with negative rewards

**Status: Proved**

Every finite simple quantitative stochastic game has a pure entropic risk-sensitive equilibrium for every base greater than one and every real risk vector. The terminal rewards can have either sign. An infinite play has reward zero.

Each player uses a strategy that secures a lower bound against all other players. If a player first chooses a different edge, the other players then enforce the corresponding upper bound. This requires only finite memory. The claim concerns Nash equilibrium. It gives no requirement of optimal play after a deviation.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact examples](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh** to check two-player examples with a chance of continued play. The proof covers randomized deviations that can depend on the full history.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
