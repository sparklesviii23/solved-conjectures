# Dimitry Shaiderman, Section 3.4 - Convergence in Markov-chain games

Consider a finite zero-sum game. An exogenous irreducible aperiodic Markov chain selects the payoff matrix. Player 1 knows the current state and maximizes payoff. Player 2 does not observe the state. Both choose actions simultaneously. The actions become public, but only player 1 observes the payoff.

For initial law $q$, let $V_\delta(q)$ be the value with weights $(1-\delta)\delta^t$, starting at $t=0$. Determine the worst-case order of $\sup_q |V_\delta(q)-V_\infty|$ as $\delta$ tends to one. Are logarithms in $1/(1-\delta)$ necessary? How does the bound depend on mixing?

Source V0790. Dimitry Shaiderman, [On the Monotonicity and Rate of Convergence of the Markovian Persuasion Value](https://arxiv.org/abs/2512.06794), §3.4, Theorem 5. The section identifies the rate question.
