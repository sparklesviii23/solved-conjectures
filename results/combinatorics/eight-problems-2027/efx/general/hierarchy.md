# EFX for groups with private goods and no inventory restrictions

**Theorem.** Split the agents into nonempty groups. Each group has a private pool of goods, possibly empty. There may be any number of additional goods. An agent $i$ values all goods outside their group's pool equally at $c_i$, and values every good of the pool at least at $c_i$. Utilities are nonnegative and additive. Suppose that in each private pool one of the following holds.

* There is a listing of its goods such that each agent of the group weakly prefers earlier goods or weakly prefers later goods. The direction is individual.
* With at most one exception in the group, every agent values their largest pool item at most as highly as their two smallest distinct pool items together. This condition need only be tested on pools of at least two items.
* The group has $r$ agents and no more than $r+3$ private goods. Their rankings and value ratios are unrestricted.

Then there is a complete EFX allocation. In particular there is no supply condition. Agents can receive items from other groups' pools.

For **four types** let any number of agents each choose one of two pairs $\{A,B\},\{C,D\}$. They value their selected pair weakly above the other pair, and tie the two types in the other pair. Each agent can order the selected two types either way with arbitrary values. These profiles satisfy the theorem for every stock vector. A type pair selected by nobody can be treated as additional goods.

For **five agents** one can use, for example, two groups of sizes three and two with arbitrarily many private goods in each. The order can reverse within each group. Alternatively in each group one member can have unrestricted values on the private pool while the others disagree freely on rankings under the stated range bound. In particular the outside value can be arbitrarily small compared to every private value.

The result also permits multiple nested levels of private pools, as explained below. The argument combines the [opposite order construction](README.md) with the [group argument](groups.md). The key point is that a group can stop before it has consumed all of its own goods.

## A local statement

Consider a group of $r$ agents, $k$ real goods and a fictitious filler worth $c_i$ to each agent $i$. Each real good is worth at least $c_i$. We first assume all $c_i>0$. We will prove the following property for several possible kinds of groups.

There is an unbounded nondecreasing sequence of integers $a(0)=0,a(1),a(2),\ldots$. For every integer $d\ge0$ and every integer
$$
a(d)\le t\le a(d+1)
$$
there is an internal EFX allocation of exactly $t$ goods. These include $\min(t,k)$ of the real goods and $\max(0,t-k)$ fillers. Each slot contains at most $d+1$ goods. Each agent $i$ receives utility at least
$$
d\max\big(\{c_i\}\cup\{v_i(g):g\text{ is a real good left unused}\}\big). \tag{1}
$$
This property only asks for existence at each count. The allocations need not be successive steps of a single run.

Here is a rule for finishing such a construction. Suppose we have obtained all required intervals before level $D$, and at level $D$ we can satisfy the requirements for every $a(D)\le t\le k$. Use the allocation at $k$ and start appending fillers only. At each step eliminate strict envy cycles and give a filler to an unenvied slot. The old slot bounds every deletion from the new one. Thus internal EFX persists and no utility falls.

Let $a(D+1)$ be the first count from $k$ onward at which every member $i$ has utility at least $(D+1)c_i$. Until this happens every unenvied slot has at most $D$ items. A larger unenvied slot would already imply the target for everyone. Thus the slot sizes stay at most $D+1$ through the stopping count. The stopping count is finite since the total size cannot increase forever with that bound. Continue for all subsequent levels, using the analogous first count. Positivity of $c_i$ ensures that these counts tend to infinity. This proves the rule.

## Constructions

**One order.** List the real goods in weakly decreasing common order followed by infinitely many fillers. Starting from empty slots, process this list by eliminating strict envy cycles and giving the next good to an unenvied slot. Every good in this slot is worth at least the new one to every observer, which preserves EFX. Set $a(d)$ to the first count at which every agent covers $d$ times the value of the next good. The condition persists because utilities weakly increase and next-item values weakly decrease. Before reaching the threshold for $d+1$, every unenvied slot has size at most $d$, so all slots have size at most $d+1$ through that count. As above, this proves finiteness and unboundedness and gives (1).

**Opposite orders.** Suppose some agents want the list in forward order and the rest in reverse. With only one nonempty side use the first construction. Otherwise let the two sides each run the first construction on the full list, from their respective ends, obtaining thresholds $a_1,a_2$. Put $A(d)=a_1(d)+a_2(d)$ and take the largest $D$ with $A(D)\le k$. Set $a(d)=A(d)$ through $D$.

For $d\le D$ and $A(d)\le t\le\min(A(d+1),k)$, write $t=t_1+t_2$ with $a_j(d)\le t_j\le a_j(d+1)$. Choose the prefixes of lengths $t_j$ from opposite ends. They are disjoint, and the two allocations together satisfy the size bound and (1). For each member of either side, all opposite goods are no better than their side's next item. Any deletion leaves at most $d$ such goods and is covered. This gives internal EFX. At $t=k$ and $d=D$, continue by the filler rule. The procedure also covers the case $k=0$.

**An unrestricted observer and bounded ranges for the rest.** Take $D=\lfloor k/r\rfloor$ and $a(d)=rd$ through $D$. For $d\le D$ and $rd\le t\le\min((d+1)r,k)$, apply the [balanced picking order](picking.md) for $t$ turns to the entire real pool, so unpicked goods remain available at every turn. Put the unrestricted agent first. Agents getting $d$ picks precede agents getting $d+1$, with the convention that all get $d+1$ when $t=(d+1)r$. Every agent gets at least $d$ picks, each worth at least any remaining real good and at least $c_i$.

For internal EFX an earlier observer covers the remaining picks of a later agent after any deletion, by comparing the picks in order. A later observer can cover the earlier agent's remaining picks other than the first pick using the same number of initial picks. When the first pick survives, this leaves at least two picks of the observer, together covering the first pick by the range hypothesis. This proves (1) and EFX. Finish at $t=k,d=D$ by the filler rule.

**Up to three more private items than agents.** For this construction replace (1) with the weaker requirement
$$
v_i(X_i)\ge v_i(Z)
\quad\text{for every set } Z\text{ of at most }d
\text{ unused real goods and fillers in total}. \tag{2}
$$
Arbitrarily many filler copies are available. Each real good can occur only once. This suffices in the combination below because an outside deletion contains actual distinct goods. Condition (1) implies (2). The filler rule works unchanged since once all real items are allocated, the tests coincide.

For $k\le r$ use singletons through $t=k$ and finish at $D=0$. Otherwise set $a(1)=r$ and use singleton allocations for $t\le r$, with sequential favorite picks at $t=r$. Each agent then covers every remaining singleton. We may assume positive item values as above.

Call an assignment with all agents holding one or two real goods *admissible* if each agent covers every singleton among the pairs and the unused real goods. It satisfies EFX and (2) for $d=1$. At least one admissible assignment has a pair. In the sequential singleton assignment, give a leftover good to an unenvied agent, who exists because envy goes toward earlier pickers.

If an admissible assignment has $s>0$ pairs, one also exists with $s-1$. Each pair owner points to their favorite individual item among all the pairs and unassigned goods. If someone points to an unassigned good, give them that good alone and free their pair. Otherwise there is a directed cycle of pair owners pointing to items in their successors' pairs, possibly a loop. Give each cycle participant the item they pointed to and return the same number of other items to the pool. Reattach one of these to each participant except one. Every affected agent now covers all of the original candidate items. All other agents retain their coverage. This proves the reduction.

Let $T$ be the greatest number of real goods used by an admissible assignment. We now have the required interval $r\le t\le T$ at level one. If $T=k$, finish at $D=1$. Suppose $T<k$. At count $T$ maximize total utility over admissible assignments. The envy graph is acyclic by cycle rotation and every root holds a pair. Indeed an unenvied singleton could receive one more real good while preserving admissibility.

At this maximum every agent covers all pairs of unused goods. Otherwise an agent desiring two such goods could receive them via an envy path from a root. On the path each earlier vertex takes its successor's original slot, freeing a pair and strictly improving total utility while preserving admissibility. If just one good $z$ remains, every agent also covers $z$ together with one filler. Otherwise use the same path and give its endpoint $z$ plus an item from the freed pair, which is at least as valuable as the filler. Consequently (2) holds at level two, by using two leftover goods or one leftover plus a filler as applicable.

By the [ordinal construction](ordinal-boundary.md) a full EFX allocation exists. All agents have nonempty slots since values are positive and $k>r$. It has a slot of size at least three, since $T<k$.

* If the largest size is three, set $a(2)=T$. At $t=k$ use this full allocation, which guarantees everyone at least $2c_i$. The only possible intermediate count is $r+2$ when $T=r+1$ and $k=r+3$. Here the maximum at $T$ has a unique pair. All agents are reachable from its owner. Every agent covers every pair drawn from this pair and the two unassigned goods together. Otherwise the same path replacement would improve the maximum. Add one unassigned good to the pair. Every resulting deletion is covered, as is the remaining good plus a filler. This supplies the missing count. Finish at $D=2$.
* A slot of size four requires $k=r+3$ and all other slots singletons. In this case disregard $T$ and use $a(2)=r+1$, $a(3)=r+2$. Keep all singleton slots and truncate the quadruple to its owner's two, three or four highest-valued members at counts $r+1,r+2,r+3$ respectively. The other agents cover every triple from the quadruple by full EFX. Its owner still covers every outside deletion and the tests (2) at the indicated levels, since omitted items and fillers are no better than any retained member. The truncations give the required intervals. Finish at $D=3$.

## Combining different groups

For the theorem let $M$ be the total number of goods and write $a_j$ for the sequence for group $j$. Choose a common $d\ge0$ with
$$
\sum_j a_j(d)\le M\le\sum_j a_j(d+1).
$$
Choose integer counts $t_j$ in the respective intervals summing to $M$, by starting at the lower endpoints and distributing the slack. Make all local allocations at these counts. There are exactly as many filler positions as unused private and additional goods together. Put these goods in the filler positions arbitrarily.

A group using fillers has exhausted its own real pool. Hence its members see all replacements at exactly their filler values. Internal comparisons are unchanged. For any observer outside a slot's group, each item in that slot is either outside the observer's private pool or a real good their group left unused. Such a deletion contains at most $d$ goods, so (2) covers it by treating all goods outside the private pool as fillers. This proves the theorem when $c_i>0$.

## Nested groups

The combination itself has the local property. Give the combined group an external filler whose value to each $i$ is at most that agent's current $c_i$. Let $k$ now count all real goods in the combined group, including additional goods. Write $A(d)=\sum_j a_j(d)$ and choose the largest $D$ with $A(D)\le k$. As in the opposite-orders construction take $a(d)=A(d)$ through $D$.

For $d\le D$ and $A(d)\le t\le\min(A(d+1),k)$ choose a split with total $t$. Fill every child group's filler positions from the unused real goods and additional goods, leaving $k-t$ goods outside. This is possible since $t\le k$. The previous comparison proves internal EFX and the size bound. Any set in (2) for the combined group is covered by the same reasoning because the external filler is weakly cheaper than each child's filler. Thus at $t=k,d=D$ we can use the finishing rule.

Consequently any group can itself be built by this combination on subgroups. For an agent at a terminal group, each step outward in the hierarchy has one common value for all goods introduced outside the previous group at that step. These values weakly decrease outward and can differ between agents. Within their terminal private pool any one of the conditions suffices. One may use arbitrarily many levels.

Finally all zero values are allowed by a limit. At every level add the same $\epsilon>0$ to every real and filler item value. This preserves orders, outside equalities and the range condition. Among allocations for $\epsilon$ tending to zero, some fixed complete allocation occurs infinitely often. All its original deletion inequalities follow by continuity. $\square$
