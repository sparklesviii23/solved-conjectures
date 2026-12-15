# The worst-case rate of empirical Nash-value regret

Junyan Liu, Haipeng Luo, Zihan Zhang and Lillian J. Ratliff, [Online Learning for Uninformed Markov Games: Empirical Nash-Value Regret and Non-Stationarity Adaptation](https://proceedings.mlr.press/v336/liu26b.html), COLT 2026, Section 2, equations (1)–(2), and the first question in Section 5.

The learner and its opponent commit to Markov policies before each episode. Their actions are simultaneous. The learner sees its own actions, rewards in $[0,1]$ and state transitions. The opponent’s actions and policies are hidden.

At each state, the benchmark takes the best learner mixture against the worst of the opponent mixtures used there in the $K$ episodes. The continuation values use the same recursion. Regret sums the benchmark at the initial state minus the expected return of the actual policy pair.

Can the worst-case upper bound of order $\widetilde O(K^{2/3})$ be improved to match the square-root lower bound, at confidence $1-\delta$ with polynomial dependence on states, actions and horizon? Treating every policy as a separate arm incurs an exponential factor.

Catalog reference V0881.
