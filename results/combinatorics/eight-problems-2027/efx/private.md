# A shared type and private types with Pareto optimality

**Theorem.** Split agents into groups of sizes $n_j>0$. There are $H$ identical shared items (coins) and $k_j\ge0$ private items of type $j$ per group. Assume strictly positive additive valuations, scaled independently so a coin is worth one. Assume for each present private type there is some $P_j\ge1$ such that
$$
v_i(j)\ge P_j\text{ inside group }j,\qquad v_i(j)\le P_j\text{ outside it}.
$$
Set $D=\max(0,\max_j P_j(\lceil k_j/n_j\rceil-1))$, using unit cutoff on absent types. A complete EFX and Pareto optimal allocation exists if
$$
H\ge\sum_j\max(0,n_j\lceil D\rceil-k_j).                     \tag{1}
$$
This works for any number of groups and unbounded supplies. All private items stay within their groups.

For question 1 take two groups, possibly also one with no private items. With unit cutoffs, one group ranks the types $A\ge C\ge B$ and the other $B\ge C\ge A$. An optional third group ranks $C$ first. If both private supplies per member lie in $[d-1,d]$ for the same integer $d\ge1$ and no third group is needed, **every** supply of $C$ works. Higher cutoffs allow both private items to exceed $C$ for some observers.

This strengthens the [group argument for EFX](general/groups.md) in this setting. The two-type efficiency certificate is related to proper allocations in [Davidiuk et al.](https://arxiv.org/abs/2601.03438). Individual utilities can fall at transitions. The key inequality connects the largest deletion price **after** a step to the least utility **before** it.

## A local sequence

Fix one group with $n$ agents, $k$ private items, cutoff $P$ and private values $b_1\ge\cdots\ge b_n\ge P$. For each coin count $m\ge0$ construct an allocation and a price $p\ge P$ on private goods, charging one for coins. Write $U(m)$ for minimum own utility and $L(m)$ for maximum price after any one deletion, or zero in the empty allocation. Require

1. internal EFX and $L(m)\le U(m)$,
2. $L(m+1)\le U(m)$,
3. anyone with $b_i<p$ owns no private item, and anyone with $b_i>p$ owns strictly fewer than $p$ coins.

At zero coins distribute the private items evenly, giving extras to the earliest agents, and choose $p=P$. For $k=0$ simply balance the coins and set $p=b_1$ at positive counts. Absent private types may use fictitious values one.

For $k>0$ run stages $s=n,n-1,\ldots,1$. On entering stage $s$ the first $s$ agents hold the $k$ private items as evenly as possible, extras on earliest indices, and have no coins. All others hold only coins. Put $q=\lfloor k/s\rfloor$.

**Raising the price.** Increase $p$ continuously from $P$ at stage $n$, or from $b_{s+1}$ at a later stage, to $b_s$. Use level $t=qp$. Give each agent after $s$ exactly $\lceil t\rceil$ coins. At an integer crossing add the new coins singly, retaining the crossing price until all tied additions are handled. Stop at the stated ceiling count for the final price. Thus every bundle costs at least $t$, and after deletion at most $t$. This holds also for the first $s$ bundles since they contain $q$ or $q+1$ private goods and no coins.

**Moving the private items.** For $s>1$, fix $p=b_s$. Agent $s$ is now the pivot. Transfer their private items one at a time to the first $s-1$ agents, keeping these agents as evenly loaded in private items as possible, giving priority to earlier indices. Write $y$ for the pivot's current private count, initially $q$. We maintain rounds in which each of the first $s-1$ agents has $q$ or $q+1$ private items, $y\le q$, and the base state at $t=qp$ has these coin counts:
$$
0\text{ for the first }s-1,\qquad
\lceil t-yp\rceil\text{ at }s,\qquad
\lceil t\rceil\text{ after }s.
$$
Initially this holds. Before each transfer some early agent has $q$ private items. Transferring one to such an agent raises the base coin count by
$$
\Delta=\lceil t-(y-1)p\rceil-\lceil t-yp\rceil\in[1,\lceil p\rceil].
$$
Fill the intermediate $\Delta-1$ counts before the transfer by adding coins one at a time to a current minimum-price bundle. Then at the next count use the new base state with $y-1$. This last change may redistribute coins.

During these intermediate additions the minimum price stays strictly below $(q+1)p$. Indeed a slot initially costing $qp$ receives at most $\Delta-1<p$ additional coins. In particular no $q+1$ slot gets a coin. No early agent receives as many as $p$ coins. At the new base the minimum price is at least $qp$, and every deletion costs at most $qp$.

Whenever all the first $s-1$ agents reach $q+1$ private items, raise $t$ continuously from $qp$ to $(q+1)p$, keeping the displayed ceiling rules at the pivot and later agents. Insert coins singly at equality, as in the price increase. During this sweep all early agents hold $q+1$ private items and no coins. Now increase $q$ by one. Continue until $y=0$, completing any final sweep. The first $s-1$ agents then hold the balanced private assignment for stage $s-1$. The pivot and the other inactive agents have the required $\lceil qp\rceil$ coins. This includes the case where $y=0$ at the start but all earlier agents already have one private item, requiring a sweep.

When $s=1$, skip the transfer procedure. Instead at $p=b_1$ and starting level $kp$ raise the level indefinitely, giving the first agent $\lceil t-kp\rceil$ coins and all others $\lceil t\rceil$, using the same single-insertion convention. This reaches every count.

## Checking the local sequence

At all ordinary levels every slot costs at least $t$ and every deletion costs at most $t$. During the intermediate additions of a transfer, take $t$ to be the current minimum price. The deletion bound follows from the old bound for unchanged bundles and the minimum-price rule for additions. Every owner attains at least their price. For an observer with $b_i\le p$, every remainder is worth at most its price. For $b_i>p$, the observer has at least $q$ private items and each remainder contains at most $q$. Hence the observer's surplus over price is at least the surplus on every remainder. During the sweep to $(q+1)p$ the same comparison holds because all the early agents have $q+1$ and the pivot has at most $q$. This proves internal EFX. The third requirement follows from the order of the values and the bound on intermediate additions.


Each single coin insertion without a transfer has deletion prices bounded by the previous level at the instant of insertion. A transfer with redistribution resets deletion prices to at most $qp$, covered even by the preceding intermediate state. If $p$ changed between two insertions, the old bundles stayed fixed and their own utilities did not change. At the instant before the next insertion they still cover the new level. Changes at a fixed count involve only increasing $p$ or a change of stage with identical allocation and price. Thus choose the **first** representative at each count, retaining the stated initial choice at zero. Its deletion prices are no larger than any later ones at that count, and its own utilities agree. This proves the second requirement, including ties and the count zero.

## Joining the sequences

Independently construct the sequences for all groups. Among nonnegative integer vectors $m$ with $\sum_j m_j=H$, **minimize**
$$
\Phi(m)=\sum_j\sum_{a=0}^{m_j-1} U_j(a).
$$
Empty sums are zero. For any $j$ with $m_j>0$, moving one coin from $j$ to any different group $l$ cannot decrease the objective, so
$$
L_j(m_j)\le U_j(m_j-1)\le U_l(m_l).
$$
An observer outside $j$ values each good there at most at its price. Consequently all deletions from positive-coin groups are covered, using internal EFX for observers in the same group.

For a zero-coin group, every outside observer sees each deletion at most at $D$ by the initial price choice. We can even replace $D$ here by $D'\le D$, the maximum actual value to an outside observer of any deletion in a starting allocation (use zero if none). Put
$$
T_j=\max\big(\{0\}\cup\{m+1:U_j(m)<D'\}\big).
$$
If the group has at least $n_j\lceil D'\rceil$ items, either every bundle has exactly $\lceil D'\rceil$ items or some bundle has more. In either case all group members cover $\lceil D'\rceil$ by internal EFX and the fact that their own types are worth at least one apiece. Thus $T_j$ is finite and at most $\max(0,n_j\lceil D'\rceil-k_j)$.

Suppose some group $l$ has $U_l(m_l)<D'$. Then $m_l<T_l$. For every other group $j$ with $m_j>0$, potential minimality gives $U_j(m_j-1)\le U_l(m_l)<D'$, so $m_j\le T_j$. This last bound also holds when $m_j=0$. Hence $H<\sum_j T_j$, contradicting (1). This proves EFX and shows that the weaker condition $H\ge\sum_j T_j$ suffices.

## Pareto optimality

Charge each type its price from the chosen local state. Fix an agent of group $j$. All items other than their own private type are worth at most their prices, and among them they initially hold only coins, worth exactly their price. If $b_i<p_j$, the agent initially holds no private item. If $b_i=p_j$, that type also has value exactly its price. In either case a weak utility improvement requires at least the old bundle price, strictly more for a strict improvement.

If $b_i>p_j$, the same follows when the private count does not increase, since the premium over price cannot rise. Increasing its count by even one forces the new price strictly above the old one because the agent started with fewer than $p_j$ coins. Summing prices over the whole allocation now excludes any Pareto improvement. $\square$

## Finite audit

The independent arithmetic tests in `private.py` check 487,256 local states for up to five agents in a group, 1,600 combinations of two or three groups, and the price comparison on 948,699 weakly preferred bundles. They include ties, empty pools, nonintegral cutoffs, and zero shared supply. These tests are separate from the proof for arbitrary real values.

