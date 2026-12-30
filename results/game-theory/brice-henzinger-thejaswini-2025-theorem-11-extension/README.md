# 151 · Brice–Henzinger–Thejaswini, conjecture after Theorem 11 - Pure entropic risk-sensitive equilibria with negative rewards

**Status: Proved**

Every finite simple quantitative stochastic game has a pure entropic risk-sensitive equilibrium for every base greater than one and every real risk vector. The terminal rewards can have either sign. An infinite play has reward zero.

Each player uses a strategy that secures a lower bound against all other players. If a player first chooses a different edge, the other players then enforce the corresponding upper bound. This requires only finite memory. The claim concerns Nash equilibrium. It gives no requirement of optimal play after a deviation.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact examples](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh** to check two-player examples with a chance of continued play. The proof covers randomized deviations that can depend on the full history.
