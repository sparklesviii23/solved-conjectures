# Additive approximation of robust Stackelberg equilibria

Jiarui Gan, Minbiao Han, Jibang Wu and Haifeng Xu, [Robust Stackelberg Equilibria](https://doi.org/10.1007/s10107-025-02291-4), Mathematical Programming, equations (4)–(5), Section 4.2 and Section 6.

Given a finite rational game with payoffs in $[0,1]$ and a fixed positive tolerance $\delta$, can a polynomial-time algorithm approximate the robust leader value to each fixed positive additive error? Alternatively, can a complexity assumption rule out a constant additive approximation in polynomial time?

For the leader mixture $x$, a follower action $j$ qualifies if

$$u_f(x,j)>\max_a u_f(x,a)-\delta.$$

The leader maximizes its minimum expected payoff over all qualifying responses. An action exactly at the lower cutoff is excluded.

The endpoint proof uses the bounded-degree gap theorem in [Dinur and Manurangsi, Theorem 6](https://doi.org/10.4230/LIPIcs.ITCS.2018.36).
