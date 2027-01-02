# Arbitrary ordinary goods and a small common pool

**Theorem.** There are $m=nq+r$ ordinary items with $0\le r<n$ and a pool of additional goods. Values are strictly positive and additive. Suppose the values on the pool are proportional across agents. In particular any number of copies of a single type works. Write $c_i$ for the value of the entire pool to agent $i$.

For each observer $i$, let $L_i(a)$ and $H_i(a)$ denote the sums of their $a$ smallest and largest ordinary item values, respectively. Assume, for every agent,
$$
L_i(k)> H_i(k-1)+c_i
$$
at $k=q$ if $q>0$ and at $k=q+1$ if $r>0$. Then a complete EFX and Pareto optimal allocation exists. There are no restrictions on the number of types, orders or ties among the ordinary items beyond these two inequalities.

This addresses question 1 with any two ordinary types and one additional type of unbounded supply subject to the value test. For instance, if all ordinary values in an agent's units lie in $[1,1+\eta_i]$, it suffices to have $q\eta_i+c_i<1$. The argument uses assignment prices as in [the upper assignment proof](activation.md) but distributes a whole pool and imposes efficiency.

## Assignment

Call $n-r$ agents short and the other $r$ long. These sets can be chosen arbitrarily under the stated assumptions. Assign each short agent $q$ ordinary goods and each long agent $q+1$. The actual ordinary assignment is chosen as follows.

Rescale the values so that all agents agree exactly on every pool item. With an empty pool any scaling works. Maximize the sum of values at the short agents, then the sum at the long agents, over assignments with the required counts. Let $X_j$ be the resulting ordinary bundles. Each short observer $i$ covers every set $X_j-\{g\}$ for a long $j$. Otherwise exchanging that set of $q$ items with $X_i$ improves the primary objective, leaving the extra good at $j$.

Within the short set choose real prices $p_j$ for the **bundles** such that
$$
v_i(X_j)\le v_i(X_i)-p_i+p_j .
$$
They exist since a cycle with positive sum of lengths $v_i(X_j)-v_i(X_i)$ would improve the primary objective by permutation. Take the longest path lengths from a fixed short agent, allowing the empty path. Removing cycles shows the lengths are finite and satisfy the inequalities.

## Filling the short bundles

Sort the additional goods in order of decreasing common value. Give each in turn to a short slot of least current price, increasing that price by its common value. Let $P_j$ be the final price at a short slot. For a slot that received a pool good $g$, $P_j-v(g)$ is at most every final price. Indeed deleting the last addition restores a previous minimum and every other pool item there is at least as valuable.

Thus every short agent $i$ covers every pool deletion in a short slot $j$, using
$$
v_i(X_j)+P_j-p_j-v(g)
\le v_i(X_i)-p_i+P_j-v(g)
\le v_i(X_i)+P_i-p_i .
$$
Deleting an ordinary item from a short slot leaves at most $q-1$ ordinary items and at most the entire pool, covered by the first value test. Deletions from long slots are covered by the ordinary exchange argument. Every long observer covers all deletions by the second value test. These arguments include $q=0$, when no ordinary deletion from a short slot is possible.

## Efficiency

In any weak Pareto improvement no agent may lose even one ordinary item, by the test at that agent's count. All counts must therefore be retained. The sum of utilities of short agents cannot increase, by the primary maximum and because the pool is already entirely at the short agents. Equality forces all pool items to remain there by positivity and the primary objective to stay maximal. Now the secondary maximum precludes any strict gain among long agents. This proves Pareto optimality.

## A weaker test

For the same construction, one only needs the following inequalities for the **constructed** bundles $Y_i$, with $k_i$ their ordinary counts,
$$
v_i(Y_i)>H_i(k_i-1)+c_i\qquad (k_i>0).
$$
They ensure the same efficiency argument and cover every deletion previously handled by the two value tests. Thus the original assumption can be replaced by a successful assignment and filling for one choice of short agents, permitting the choice to depend on the input. All comparisons are in consistent units for each observer.

