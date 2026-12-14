# Equivalence with a one-letter alphabet

Gerco van Heerdt, Justin Hsu, Joël Ouaknine and Alexandra Silva, *Convex language semantics for nondeterministic probabilistic automata*, [Definitions 3.1 and 3.5, Section 5 and Corollary 5.2](https://doi.org/10.1016/j.tcs.2025.115191).

For a finite set of states, let $\gamma(s)\in[0,1]$ be rational. Give each state a finite nonempty set $D_s$ of rational probability distributions on the states. Put

$$v_0=\gamma,\qquad v_{t+1}(s)=\max_{d\in D_s}\sum_q d(q)v_t(q).$$

Given two such systems with designated initial states, is equality of their values for all integers $t\ge0$ decidable? Also consider minimum in place of maximum.
