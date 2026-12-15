# Optimal worst-case probability of finding a positional scoring winner

Daniel Halpern, [New Paradigms in Social Choice](https://dash.harvard.edu/handle/1/42725824), Harvard University, 2025. See Section 4.6, p. 117, the ranking model on pp. 89–91, and Theorems 4.5.1 and 4.5.2.

There are $m$ candidates. A profile is a probability distribution on their strict rankings. For a fixed scoring vector $\alpha$, candidate $i$ receives the expectation of $\alpha_j$ where $j$ is the rank of $i$.

A query on at most $t<m$ candidates returns their exact induced ranking distribution. Assume that the complete set of queries suffices to find a winner. What is the optimal worst-case probability of finding a candidate with maximum expected score with at most $q$ adaptive randomized queries?

The proof uses the unrestricted query model. It allows a choice of action probabilities at each exact transcript. It gives a limit formula for all parameters and closed forms in specified ranges. No effective convergence rate or general finite implementation of the optimal strategy is asserted.
