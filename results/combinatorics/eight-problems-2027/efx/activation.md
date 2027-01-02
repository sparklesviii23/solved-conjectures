# EFX with arbitrary upper goods and a singleton in the lower tier

**Theorem.** There are at most $n$ upper goods, $m$ copies of a good $h$, and one more good $g$. Every agent weakly prefers every upper good to both $h$ and $g$. With nonnegative additive valuations there is a complete EFX allocation. The agents can have unrelated rankings of the upper goods and can disagree on the order of $h,g$. The number of agents and $m$ are arbitrary.

For four types this covers any two upper types with at most $n$ copies in total and two lower types of which one is a singleton. For five agents there may be five different upper goods. The proof uses the price interpretation of [Zgonnik, Davidiuk and Ignatiev](https://arxiv.org/abs/2612.48045) and an assignment with prices determined by longest paths. The choice of the exceptional recipient uses the fractional part of a price.

## Prices for the upper assignment

We may assume positive valuations by adding a common positive number to every item value and taking a limit, since there are finitely many allocations and the EFX inequalities are closed. Normalize separately so every agent values $h$ at one. Make one slot per upper good and add empty slots to obtain $n$ slots. Choose a slot assignment maximizing total normalized value. Index slots so agent $i$ has slot $i$. Write $H_{ij}$ for the value of the upper contents of slot $j$ to agent $i$, and $r_i$ for their value of $g$.

Give the directed edge from $i$ to $j$ length $H_{ij}-H_{ii}$. Every cycle has nonpositive total length by maximality of the assignment. Thus the price vectors satisfying
$$
p_j\ge p_i+H_{ij}-H_{ii}
$$
form a nonempty convex set. Indeed for any start $j$, let $p^j_k$ be the greatest length of a walk from $j$ to $k$. Such a maximum exists by removing cycles, $p^j_j=0$, and these are feasible prices. Every slot is reachable from $j$ by a simple path on which all the inequalities at $p^j$ are tight. Moreover $p^j_k\le p_k-p_j$ at any feasible prices, by summing along a path.

At any feasible prices put $S_i=H_{ii}-p_i$. Then $H_{ik}\le S_i+p_k$ for every $i,k$. Add the $m$ copies of $h$ one by one to slots of minimum current price, increasing the chosen price by one each time. Write $T(p)$ for the final minimum. It is the $(m+1)$st smallest entry, counting multiplicity, of the union over slots of the lists
$$p_k,p_k+1,\ldots,p_k+m.$$
Thus $T$ is continuous, nondecreasing in each starting price, and increases by exactly $c$ if all starting prices increase by $c$. In particular $T(p^j)$ is the minimum possible value of $T(p)-p_j$. When $T(p)-p_j$ is a nonnegative integer $d$, we can give exactly $d$ copies to slot $j$, leaving it at the final minimum. Indeed all its entries strictly below $T$ are selected, and we can skip its entry at $T$ since at least $m+1$ entries are at most $T$.

Before adding $g$, everyone has value at least $S_i+T(p)$. Any slot with some $h$ has price at most $T(p)+1$, so every deletion leaves a value at most $S_i+T(p)$ to agent $i$, since each upper good is worth at least one. Slots with no $h$ have at most one good.

If $p_j=T(p)$ at some feasible prices, leave slot $j$ free of $h$ by the tie rule. Assign $g$ there. Every deletion from the new bundle has value at most $H_{ij}\le S_i+T(p)$ because $g$ is no better than any upper good. This works also for an empty slot.

We may therefore suppose no such equality occurs. By continuity and convexity, the set of slots with $p_j<T(p)$ is the same at every feasible price vector. Call these slots active. They form a nonempty set because the final minimum is at least the initial minimum.

## Giving the exceptional item through a path

For each active $j$, use $p=p^j$, put $t=T(p)>0$, $d=\lceil t\rceil$, and set
$$
\beta_j=\max_i\big(H_{ij}+r_i-S_i\big).
$$
Here $p_j=0$. We first solve the problem whenever some active $j$ has
$$\beta_j\ge t-(d-1).$$

Choose a maximizing agent $i$ and a tight simple path from $j$ to $i$. Give each agent before the endpoint the next slot, ending with the original slot of $i$, and give the freed slot at $j$ to $i$ with $g$ added. A path of length zero simply adds $g$ at $i$. Raise the starting price of slot $j$ to $\beta_j$. Every agent now attains exactly their old surplus $S$ over the price of their assigned slot. This follows by tightness along the path and the choice of $i$ at its end. Also every observer $l$ values each slot at most at $S_l$ plus its new price, by the definition of $\beta_j$.

**Case $\beta_j\ge1$.** Allocate the $h$ goods by the same minimum-price rule with the changed starting prices, and denote the final minimum by $T'$. We have $T'\ge t>0$. All final utilities are at least $S_l+T'$. Each slot containing $h$ again has price at most $T'+1$. For the exceptional slot with $y>0$ copies of $h$, deleting $g$ leaves value at most $S_l+y$, covered since $\beta_j\ge1$. All other deletions subtract at least one. If $y=0$, every deletion from that slot is worth at most $H_{lj}\le S_l<S_l+T'$ to each observer.

**Case $t-(d-1)\le\beta_j<1$.** Here $t$ is nonintegral. Use the counts of $h$ in the original minimum-price procedure at $p^j$, in which $j$ necessarily gets $d$ copies. Move one of them to any slot finishing at $t$, necessarily distinct from $j$. With the new starting prices all slots now finish at or above $t$, and all slots with $h$ finish at most at $t+1$. Indeed the exceptional slot has price $d-1+\beta_j\in[t,t+1]$. Thus deletion of any item worth at least one is covered. Deleting $g$ leaves value at most $S_l+d-1<S_l+t$. This proves EFX.

## The remaining case

We now have $\beta_j<t-(d-1)\le1$ at every active start, with $t,d$ taken at that start. In particular every agent $j$ in an active slot has $r_j<1$, since their own term in the defining maximum is $r_j$.

Pick any feasible $p^*$ and a slot $j$ attaining the final minimum after adding the $m$ copies. This slot is active. Set $t=T(p^j)$ and $d=\lceil t\rceil$. The number $T(p^*)-p^*_j$ is an integer at least $t$, hence at least $d$. By continuity on the segment from $p^j$ to $p^*$, choose feasible $p'$ with $T(p')-p'_j=d$. At $p'$ keep the original assignment, allocate the $h$ goods with exactly $d$ of them in slot $j$ by the tie rule, and append $g$ there.

For every agent deletion of $g$ from this slot is covered because it leaves a slot of minimum price. For an agent originally in an active slot, all other deletions are covered as well since $r_i<1$. For an agent $i$ in an inactive slot, use the inequalities at the **earlier** vector $p^j$. There $p^j_i>t$, so
$$
H_{ij}+r_i+d-1
\le H_{ii}-p^j_i+\beta_j+d-1
< H_{ii}-p^j_i+t
< H_{ii}.
$$
Every deletion other than $g$ leaves at most the left side, while $i$ still has at least $H_{ii}$. All other slots already satisfy the deletion inequalities. This completes the proof.

## Larger upper bundles

The argument permits an arbitrary partition of the upper goods into $n$ initial slots, with positive value for $h$ and the same ordering between tiers, subject to the following sufficient test. Take a maximizing initial assignment, form the prices as above, and check for every $i$ that
$$
\max_{b,\ x\in b} v_i(b-\{x\})\le H_{ii}+T(p^i).
$$
Here $b$ runs over initial upper bundles and the maximum is zero if all are empty. Indeed $S_i+T(p)\ge H_{ii}+T(p^i)$ for every feasible $p$. This lower bound on utilities holds in every final construction, including after the path reassignment. It takes care of every deletion from slots without $h$ or $g$. All other comparisons are unchanged.

For example, the test holds if every observer values every upper-slot remainder at most as highly as every upper slot. To see this choose a slot of minimum starting price and use $H_{ik}\le S_i+p_k$. This includes partitions into slots of size $k\ge1$ when each agent values each upper good at least $(k-1)/k$ times their own maximum upper-good value.

**A condition allowing unequal upper bundles.** Take $k$ copies of $A$ with $0<k<n$ and $(n-k)q+s$ copies of $B$, where $q\ge1$ and $0\le s<n-k$. Suppose at least $k+s+1$ agents value $A$ at least as highly as $q$ copies of $B$. The upper goods may exceed the lower goods by arbitrary factors. The theorem applies, without any further ranking restrictions. Indeed make $k$ slots of one $A$, $s$ slots of $(q+1)B$, and the remaining slots $qB$. Under any maximizing assignment some recipient of $qB$ values $A$ at least as highly as $qB$. Thus every feasible price vector puts an $A$ slot at least as high as a $qB$ slot. Identical slots have equal prices and the longer $B$ slots have higher prices. A minimum-price slot therefore provides at least the value of every upper deletion to each observer. The sufficient test follows. Zero values of $h$ in this application follow by a limit, lifting tied upper values if necessary. More explicitly add $\epsilon$ to both lower items and to $B$, and $q\epsilon$ to $A$.

## Exact algorithm

For rational data with positive $h$, [activation.py](activation.py) implements the singleton-slot construction. The price vector with largest possible $T-p_j$ can be taken to be $p_k=-p^k_j$, since this is feasible by the longest path inequalities, and dominates every price vector normalized at $j$. For any target integer $d$ between the minimum and maximum of $T-p_j$, the price crossing on a line segment is found by testing its endpoints and all points at which some entry of a slot list minus $p_j$ equals $d$. These suffice because the list entries vary affinely. If an entry stays at $d$ along the entire segment, an endpoint of any subinterval on which it is the requested order statistic also attains $d$.

The implementation uses an assignment algorithm, longest paths, and rational comparisons. It checks every deletion of the resulting allocation separately. Run `python3 -IS activation.py` to exercise all four branches on 10,598 profiles. The checks are a test of the implementation. Existence for arbitrary real inputs follows from the proof.
