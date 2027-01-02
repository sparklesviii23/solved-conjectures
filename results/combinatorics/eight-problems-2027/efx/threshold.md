# Zero values, an effective threshold and sharpness for fractional efficiency

The [abundant goods proof](abundant.md) extends to **all nonnegative additive valuations**. In particular it applies to questions 4 and 8 for any fixed valuation matrix when all stocks are sufficiently large, and still allows a single additional item. It gives fractional Pareto optimality together with EFX including zero-value deletions. The threshold is computable for real algebraic data. This note also gives a finite linear test for individual inventories.

## Separating different utility scales

First set aside globally worthless goods. They can all be added at the end to one unenvied bundle. Such a bundle exists because the strict envy graph of a Pareto optimal allocation is acyclic. Removing a worthless item there leaves the previous unenvied value, and all other comparisons are unchanged. If all goods are worthless the conclusion is immediate.

An agent who values none of the present goods receives nothing. If some remaining agent values only the optional item, give it to one such agent and give the others of this kind nothing. Apply the theorem without the optional item to the remaining agents and ordinary goods. No observer can object to a deletion from a singleton, and the removed agents see all ordinary goods as worthless. The singleton owner needs the whole singleton to maintain utility even under fractional improvements. The allocation also admits a positive welfare certificate by choosing the recipient's weight sufficiently large. Thus it suffices to handle the case where every remaining agent values some growing ordinary type positively.

Take fractional logarithmic optima as before, with utilities $u_i^m$. They are feasible with positive utilities by equal splitting, and $u_i^m\to\infty$ for every $i$ by envy-freeness. Pass to a subsequence so that the positive assignment entries are fixed and every ratio $u_i^m/u_j^m$ has a limit in $[0,\infty]$. Group agents with ratios converging to finite positive numbers into classes, ordered from smaller utilities to larger. Every type goes to just one class, since positive recipients for that type have a utility ratio equal to the fixed ratio of their positive valuations. Furthermore a smaller class values all goods assigned to a larger one at zero. Otherwise the smaller agent's marginal value divided by utility would eventually exceed that of the assigned recipient.

In each class restrict to the agents and goods of that class. There are fixed positive limiting weights after multiplying $1/u_i^m$ by the utility of any reference member of the class. Every price in the class has a positive limit because every type has a positive recipient. Thus all the properties used after the normalization step in the abundant goods proof hold. Each agent has some divergent entry after passing to a subsequence, by divergent utility. All assigned goods have positive value to their recipients. The two gap arguments and greedy rounding only use positivity of prices and weights, together with nonnegativity of the other values. Apply them within each class, using the optional item in the one class where it was assigned if present.

To make this restriction precise, the sequences of modified bundles used in the gap argument may be required to differ from the original bundles in every coordinate by little-oh of the reference utility of their class. Erasing bounded entries satisfies this. Every divergent original entry is at most a constant times that utility because its owner values it positively. The slowly growing transfers preserve the requirement. Pooling preserves it for **own utility**, since the members of a pool value its items at their common prices after scaling and the old price differences are bounded. The number of items at any member stays at most a constant times that class's reference utility.

Consequently larger classes strictly prefer their own bundles to those in smaller classes for large $m$. In the reverse direction, all outside values in question are zero. Finally the class weights can be rescaled to make one global supporting system. Start with the largest class, then give each successive smaller class a multiplier large enough to beat all existing weighted valuations on its goods. This does not affect the earlier supports because smaller classes value those goods at zero. This proves the nonnegative extension.

## A finite linear test

Apply the preliminary removals above. Let $t$ be the number of ordinary types, $V$ the largest value and $v$ the **smallest positive** value among the remaining entries. Use
$$
B=2V\left(t(1+2V/v)+1\right)+1 .
$$
Enumerate partitions into groups $G$ with nonempty ordinary support sets $S_G$ and a recipient $r$ for the optional item if present. For each pattern perform the following two linear tests.

1. Find positive weights $\beta_i$ and positive prices $p_g$ with $p_g\ge\beta_i v_i(g)$ everywhere. Require equality on every pair $i\in G,g\in S_G$ and at the optional item for its designated recipient. Positivity can be imposed by lower bounds one, by common scaling.
2. Find nonnegative ordinary quantities $y_{Gg}$ per member of each group, zero off $S_G$, with $\sum_G |G|y_{Gg}=k_g$ for each stock $k_g$. For $i\in G$ and every different group $H$ require
$$
v_i(y_G)-v_i(y_H)\ge B .
$$

Any successful pair of tests suffices. Round the **group totals** down and distribute the remaining units of each type to groups with positive fractional remainders, at most one unit per such group. Pool and assign by the descending price rule, putting the optional bundle with its designated recipient. Within each group, the largest ordinary price divided by the smallest is at most $V/v$. For the group receiving the extra item, the same ratio bound includes its price by considering the designated recipient. Thus each person's ordinary quantities differ from the tested vector by at most $1+2V/v$ per coordinate by the greedy block estimate. The two errors and the extra item are covered by $B$. Between groups there is no envy. Internal EFX and fractional Pareto optimality follow as before.

These tests cover every sufficiently large **real** ordinary stock vector before rounding. Otherwise run the fractional sequence argument on uncovered real vectors, with minimum coordinate tending to infinity. Within each scale class use the components at the end of the gap argument as the groups, and take their fractional averages before rounding. These pass all the required comparisons eventually within the scale class. The supports admit global prices as shown above. Across scale classes, the comparisons from a larger to a smaller class diverge, and the reverse comparisons also diverge because the observer's own value diverges while the target value is zero. This contradicts noncoverage.

Consequently a threshold can be computed using linear inequalities only. For each supporting pattern passing test 1, project the inequalities in test 2 onto the stock coordinates, for example by Fourier–Motzkin elimination. Form the complement of the union and test whether it contains a point with all coordinates at least $K$, using strict inequalities for the negations where needed. Increase the positive integer $K$ until it does not. This terminates by real coverage and uses only exact comparisons and arithmetic for real algebraic inputs. It computes a sufficient threshold. It need not be the least threshold for actual allocation existence.

## Two extra copies can preclude fractional efficiency

The additional-item clause is sharp for this stronger notion of efficiency, even with two agents. Take $2m$ ordinary items each worth one to both agents and two additional copies worth $2/5$ each to the first agent and $3/10$ each to the second. For $m\ge2$ EFX forces each agent to have an ordinary item. Fractional Pareto optimality then forces both extra copies to the first agent, since the first can pay $7/20$ of an ordinary item for one copy at the second, strictly benefiting both.

If the first agent receives at least $m$ ordinary items the second objects after deleting one extra copy. If the first gets at most $m-1$, their utility is below $m$ while a deletion from the second leaves at least $m$. The ordinary stock may be split into two named types with identical values and arbitrarily many copies of each. This argument concerns fractional efficiency only. In the discrete problem, giving each agent $m$ ordinary items and one extra copy is EFX and Pareto optimal. No agent can lose even one ordinary item in a weak improvement, and the extra copies must then stay split.

