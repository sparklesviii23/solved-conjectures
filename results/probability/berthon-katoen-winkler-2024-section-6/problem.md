# Sure parity and multiple probabilistic parity objectives

Raphaël Berthon, Joost-Pieter Katoen and Tobias Winkler, [Markov Decision Processes with Sure Parity and Multiple Reachability Objectives](https://arxiv.org/abs/2408.01212), Section 6. The question replaces the probabilistic reachability objectives by parity objectives.

Given a finite rational Markov decision process, an initial state, parity objectives $\Omega_0,\ldots,\Omega_d$ and rational thresholds $0<q_i<1$, decide if a policy satisfies both requirements.

1. Every path consistent with the policy satisfies $\Omega_0$. This includes paths of probability zero.
2. Each $\Omega_i$ with $1\le i\le d$ has probability at least $q_i$.

Randomization and unbounded memory are allowed. The proof uses the qualitative decision theorem for one sure and one almost-sure parity condition as stated in [Chatterjee and Piterman, Theorem 1](https://doi.org/10.4230/LIPIcs.CONCUR.2019.6).
