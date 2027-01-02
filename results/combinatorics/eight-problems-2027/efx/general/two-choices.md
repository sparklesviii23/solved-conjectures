# Even two possible values of the last agent can need different partitions

**Proposition.** For every $n\ge3$ there is an instance on $n+4$ goods where $n-1$ agents are fully specified and only two possible positive additive valuations remain for the last agent. These two valuations have the **same strict order of all individual goods**. There is no single partition into $n$ bundles for which each of the two profiles admits an EFX assignment, even allowing the entire matching to change. Each profile separately admits EFX.

This rules out one possible route to the five-agent problem with nine goods. It does not give a counterexample to ordinary EFX.

## Construction

There are seven core goods numbered $1$ to $7$, and $n-3$ additional goods called $T$. Initially use the following unperturbed rows, with $p$ and $q$ the two possibilities for the last agent.
$$
\begin{array}{c|c|rrrrrrr}
 & \text{each }T & 1&2&3&4&5&6&7\\\hline
 a&1&12&10&1&1&3&1&4\\
 b&1&1&19&11&11&1&4&2\\
 \text{each of }n-3\text{ copies of }p&4&2&1&0&0&0&0&0\\\hline
 p&4&2&1&0&0&0&0&0\\
 q&2&2&2&2&2&1&0&0
\end{array}
$$
List the $T$ items in any fixed order first, then the seven core goods in order. Add $2^{-j-1}$ to the value of the item in position $j$, starting from $j=1$, in each row. This gives strictly positive valuations and exactly the same strict item ranking for $p,q$. Since the sum of all perturbations in a row is less than $1/2$, every strict violation of an EFX inequality with the integer data remains strict. It is enough to rule out a common partition before perturbation.

## Reduction to three slots

In the profile with final row $p$, there are $n-2$ agents of that row. If any $T$ is not a singleton, some deletion leaves a $T$. Every $p$ agent then needs at least four, which is impossible since the core is worth only three to that row and there are only $n-3$ extra goods. Thus the $T$ goods are singletons.

Every bundle in a feasible partition after perturbation is nonempty, since an empty recipient would strongly envy a bundle of size at least two. Three nonempty slots remain for the seven goods. For any core partition let $d_i$ be the maximum value left by any one deletion in any of its three slots for row $i$. Write $N_i$ for the slots worth at least $d_i$ to that row. Write $F$ for the set of slots that can be left free while assigning $a,b$ distinct acceptable slots, in either order. The minimum $d_a,d_b$ over the core partitions are nine and eleven, respectively. Neither row can take a $T$ singleton.

The profile with final row $p$ requires $F\cap N_p\ne\varnothing$, since one of its $p$ agents must take the remaining core slot. If $d_q>2$, the profile with final row $q$ requires $F\cap N_q\ne\varnothing$ as well, since $q$ cannot then take a $T$ singleton.

The following counts are over all partitions of the seven goods into three nonempty unlabeled slots. They can be reproduced by [two-choices.py](two-choices.py), using integer arithmetic only.

| First applicable reason | Count |
|---|---:|
| $F$ is empty | 123 |
| $F\cap N_p$ is empty | 166 |
| $d_q>2$ and $F\cap N_q$ is empty | 12 |
| Remaining | 0 |

These $301$ partitions exhaust the possibilities. The final row cannot be left unspecified even up to the two choices above.

The accompanying script also exhibits EFX assignments for the perturbed core profiles separately. For the construction at arbitrary $n$, assign each known copy of $p$ a $T$ singleton. The script checks the core assignments with the largest perturbations arising at $n=3$. Their core comparisons also hold at larger $n$ since all core perturbations then scale down together while preserving integer comparisons. Comparisons against singleton targets are automatic, and no known copy of $p$ can prefer the entire core to its $T$. $\square$

## When the assignment itself is fixed

For $n\ge3$, the largest universal bound for committing to both the partition and its assignment knowing the last agent's full ordinal ranking is exactly $n+2$ goods.

**Positive direction.** Use the [reserved-slot construction](reserve-boundary.md) through $n+2$ goods. In the case of one triple and all other slots singletons, give the last agent the triple. If all slots have size at most two, give that agent a slot containing a highest-ranked good among goods in pairs, using any slot if no pair exists. Every possible deletion is covered for the last agent regardless of magnitudes, and the known agents can be matched to the rest.

**Negative direction.** Use six core goods, with two known rows
$$
a=(4,1,1,1,1,1),\qquad b=(1,6,3,3,1,1).
$$
The final agent ranks the core in this order. Test the four step valuations giving value one to the first $1,2,4,6$ goods respectively and zero to the rest. As above, add tiny descending binary fractions if strict positive data are wanted. An assignment serving all four perturbed rows must serve all four step valuations before perturbation.

For three agents, item 1 must be a singleton. If it has a companion, the first step valuation forces it into the final agent's slot. Agent $a$ would need four other goods, leaving no item for $b$. With item 1 alone, its recipient cannot be the final agent, since the uniform step valuation would object to a deletion from a slot of size at least three. Nor can it be $b$, since one of the other slots contains at least two goods, including one valued at least three by $b$ (there are three such goods outside item 1). Thus $a$ must hold item 1.

Of the remaining slots, the final agent cannot hold a singleton, by the uniform test. If $b$ holds item 2 alone, deleting a low item from the final slot leaves value seven to $b$, exceeding six. Thus item 2 has a companion and must go to the final agent by the second step valuation. Agent $b$ must have both items 3 and 4 to reach at least six. If $b$ has just these, the final slot has items 2, 5 and 6, again leaving seven after a deletion. If $b$ has a third good, the first-four step valuation objects to deleting that good, since items 3 and 4 remain while the final agent has just one of the first four core goods. This rules out every assignment.

For larger $n$ add $n-3$ goods $T$ ranked first, worth zero to $a,b$. Add $n-3$ known agents valuing each $T$ at two, item 1 at one, and all other core items at zero. In the final agent's four tests give every $T$ value one, and also test the prefix containing exactly the $T$ goods. These are all compatible with the same strict ranking after the stated perturbation. If a $T$ shares a slot, each extra agent and the final agent need a $T$ by the last test, which is impossible. The $T$ singletons are unacceptable to $a,b$ because there are six positive core goods and only three core slots. If the final agent holds a $T$, the uniform test forces the core into three pairs. Then both $a$ and the extra agent holding a core pair would need the pair containing item 1, which is impossible. Thus all $T$ singletons go to extra agents and the three-agent contradiction applies.

The stronger requirement here fixes the slot of the last agent. The preceding $n+4$ construction rules out even fixing the partition alone. The [ordinal construction](ordinal-boundary.md) establishes the sharp threshold $n+3$ for that more permissive problem.

## A single uncertain item for three agents

For the three-agent core keep $a,b$ and replace the two final rows by
$$
p'=(10,6,4,4,1,0,0),\qquad q'=(6,6,4,4,1,0,0).
$$
Apply the same perturbation. The value of only the first item is unknown, and it is strictly favorite under either choice. Among the 301 partitions, 12 permit the first final row before perturbation and 10 permit the second, with no overlap. Each profile separately remains solvable after perturbation. The script checks this variant too.
