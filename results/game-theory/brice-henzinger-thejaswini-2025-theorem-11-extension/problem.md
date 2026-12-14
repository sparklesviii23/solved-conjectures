# Pure entropic risk-sensitive equilibrium in simple quantitative stochastic games

Léonard Brice, Thomas A. Henzinger and K. S. Thejaswini, [Finding Equilibria: Simpler for Pessimists, Simplest for Optimists](https://doi.org/10.4230/LIPIcs.MFCS.2025.30), MFCS 2025, article 30. See Definitions 2, 6 and 7 and the conjecture immediately after Theorem 11 on page 30:9.

In a finite turn-based game with public histories and fixed chance transitions, a terminal vertex gives a vector of rewards. An infinite play gives zero. Does a pure equilibrium always exist when negative rewards are allowed?

Player $i$ maximizes $-\rho_i^{-1}\log_\beta E[\beta^{-\rho_i X_i}]$ for $\rho_i\ne0$, and $E[X_i]$ at zero. Here $\beta>1$ and the risk parameters are real. No payoff constraints are imposed. The proof also explains what changes on an infinite graph.
