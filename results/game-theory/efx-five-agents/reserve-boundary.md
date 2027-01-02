# The exact small-goods threshold for a reserved slot

Suppose $n-1$ agents are known, and we seek a partition into $n$ slots such that **any** one slot can be reserved. The known agents must be assignable to the rest while covering every deletion from every slot, including the reserved one. This is the strengthening used in [the ranking arguments](ordering.md). For $n\ge3$ the largest universal bound on the number of goods is exactly $n+2$.

## Positive result through $n+2$

The known agents can have any monotone valuations. The desired property is equivalent by Hall's theorem to $|N(S)|\ge |S|+1$ for every nonempty group $S$ of known agents, where an agent accepts a slot if it covers all one-good deletions.

With at most $n$ goods use singleton or empty slots. Otherwise let the $n-1$ agents in any order pick a favorite remaining singleton. Among permutations of just these picked goods that keep every agent at least as well off as with their own pick, take one maximizing the sum of own utilities. Each agent still weakly prefers their assigned good to every leftover singleton. If two goods are left, use them as a pair in the last slot. Every agent accepts their matched singleton and the pair, which gives the required surplus.

Suppose three goods remain. If nobody prefers any pair of them to their matched singleton, keep the three together. The same surplus argument applies. Otherwise put a desired pair into the spare slot, temporarily withholding the third good $z$. All the matched singletons and the pair are still acceptable to their respective agents. This partition of the goods other than $z$ has the required Hall surplus.

Among matchings of the $n-1$ agents to these $n$ slots giving each at least their matched-singleton utility, maximize the sum of utilities. It strictly increases, since someone wanted the pair and could move to it. Hence the pair must be matched, by the earlier maximality over permutations of singletons alone. The free slot is now a singleton $x$. Nobody strictly prefers $x$ to their match, by maximality, and everyone also covers $z$ by the original picking rule. Add $z$ to $x$.

Every matched agent still covers all deletions from the new pair. For any nonempty group $S$, if one member accepts $\{x,z\}$, then their matched slots plus that pair supply $|S|+1$ slots. Otherwise each member rejects $\{x,z\}$ because of a deletion from a different slot, by monotonicity. Their thresholds have not increased and no old acceptance disappears. This proves Hall surplus and finishes the argument.

## Failure at $n+3$, even with a common ranking between tiers

For every $n\ge3$ use the following positive additive valuations. There are three upper goods $A,B,C$, an additional $n-3$ upper goods of type $T$, and three lower goods $D,E,E$. The first two rows occur once each and the last row $n-3$ times.
$$
\begin{array}{c|rrrr|rr}
 & A&B&C&T&D&E\\\hline
1&8&5&10&5&1&4\\
2&7&10&5&5&4&2\\
3&2&2&2&10&1&1
\end{array}
$$
Every agent strictly prefers every upper good to every lower good. In any feasible partition the $T$ goods must be singletons. Otherwise a deletion could leave a $T$, making the last group require value at least ten. All the non-$T$ items together are worth nine to that group, so at most $n-3$ slots could be acceptable to it.

It remains to distribute $A,B,C,D,E,E$ into three slots. Label the $E$ copies separately and put $A$ in the first slot by symmetry. For a row $i$ and slot $j$, let $s_{ij}$ be its value and $d_i$ the largest $s_{ij}$ minus a cheapest member of that same slot, maximizing over nonempty slots. Let $N_i$ consist of slots with $s_{ij}\ge d_i$. Over the $3^5=243$ choices the minimum thresholds are respectively eight and seven, so neither of these agents accepts a $T$ singleton. The counts by $|N_1|$ (rows) and $|N_2|$ (columns) are
$$
\begin{pmatrix}
117&50&10\\
50&8&0\\
8&0&0
\end{pmatrix}.
$$
In the eight cases with both counts two, the accepted sets coincide. Thus either a singleton agent or the two together violate the required surplus. See [reserve-boundary.py](reserve-boundary.py) for all calculations.

This separates a last chooser from ordinary EFX. Indeed the three lower goods in this example form one block to which the [three-good insertion theorem](tail.md) applies if the final agent also respects that tier order. The counterexample does not rule out an ordinary EFX allocation.

## Knowing a fixed number of the last agent's favorite goods

The obstruction persists if a prescribed finite number $r\ge1$ of the last agent's highest-ranked goods and their order are public. The agent need not make a free choice. Even if one may adapt the matching and their assigned slot **after** seeing their full valuation, no single fixed partition need work for every additive valuation consistent with this prefix.

Start with the $n+3$-good obstruction above and add $nL$ padding goods, where $L=r+2$. Each known agent values every padding good at the same amount $M$, greater than the total value of all original goods to any known agent. Designate any $r$ padding goods as the public prefix. For a fixed finite partition, existence of an EFX assignment for given valuations is a closed property, by the finite union over matchings. Thus it suffices to test weak rankings and zero values obtained as limits of positive valuations satisfying the strict prefix.

First let the last agent also value every padding good at $M$ and all originals at zero. In any EFX allocation each slot must contain exactly $L$ padding goods. If the largest count is at least $L+1$, then some slot has at most $L-1$ and its owner objects to deleting a padding good in the largest slot.

Fix such a balanced partition. Some slot $X$ cannot be reserved for the last agent even when only the known agents' deletion comparisons are tested. Otherwise deleting the $L$ padding goods from each slot would give a universally reservable partition of the original goods, since all old deletion inequalities persist after subtracting the common $LM$.

Now the last agent assigns value one to the padding goods in $X$ and to the public prefix and zero to all other goods. Any other slot is worth at most $r$. A deletion in $X$ can leave $L-1=r+1$ padding goods worth one each. Thus the last agent must receive $X$, a contradiction.

This result concerns advance commitment to a partition. For an entire public ordinal ranking, see [the stronger two-profile obstruction](two-choices.md). Neither obstruction addresses allocations chosen after all valuations are known.
