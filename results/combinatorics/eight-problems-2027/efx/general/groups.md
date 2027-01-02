# EFX for several groups with private pools and a shared good type

**Theorem.** Split the agents into nonempty groups $G_j$ of sizes $n_j$. Split the goods into disjoint pools $P_j$ and $H$ copies of a common type $h$. For each agent $i\in G_j$, write $c_i=v_i(h)$ and suppose
$$
v_i(x)\ge c_i\ge v_i(y)
\qquad(x\in P_j,\ y\in P_k,\ k\ne j).
$$
The two inequalities are separate requirements, including for groups with an empty private pool. Valuations are nonnegative and additive. Assume each group has an internal EFX allocation of its private pool. Put $D$ equal to the largest size of any bundle in these starting allocations.

A complete EFX allocation exists whenever
$$
H\ \ge\ \sum_j\max\{0,(D-1)n_j-|P_j|\}.
$$
Only shared goods move between groups. Inside each group the allocation can change without decreasing anyone's starting utility. The agents need not agree on the order within their own private pool, or on the order of outsiders' goods.

## Proof by growing each group separately

For each group, fix an infinite sequence of internal EFX allocations starting with its private pool. At each step eliminate strict envy cycles in the group and give another copy of $h$ to the owner of an unenvied bundle. Cycle rotations preserve EFX and strictly improve participants' utilities. Every member regards $h$ as a least valuable good in every bundle of this group. Thus every deletion from the enlarged bundle is covered by its old unenvied value. Each step preserves EFX and all utilities weakly increase.

Consider sending one group enough copies to ensure that every member $i$ has utility at least $(d-1)c_i$, where $d\ge D$ is a positive integer. Stop the first time this happens. Call the number sent $a_j(d)$.

* If the group has a bundle with $d$ goods, every member is already covered by internal EFX against that bundle. This holds for its own owner as well by monotonicity.
* While someone is below the target, an unenvied bundle has at most $d-2$ goods. Indeed, any unenvied bundle of size at least $d-1$ would itself guarantee the target to everyone. Consequently a step toward the target only enlarges a bundle to size at most $d-1$.
* Therefore the target is reached in finitely many steps and
$$
a_j(d)\le \max\{0,(d-1)n_j-|P_j|\}.
$$
If the target fails initially every starting bundle has size at most $d-1$, and once there are $(d-1)n_j$ goods all bundles must have that size.

From the time $a_j(d)$ up to and including $a_j(d+1)$, all members still meet the first target and every bundle has size at most $d$, by the second observation applied with $d+1$. If all $c_i$ in some group are zero, both these times are zero, which causes no problem.

When at least one $c_i$ is positive, the sum $A(d)=\sum_j a_j(d)$ is nondecreasing and unbounded. For $D=0$ start at $d=1$. By hypothesis $H\ge A(\max(1,D))$, so choose $d\ge\max(1,D)$ such that $A(d)\le H\le A(d+1)$. Choose integer counts $z_j\in[a_j(d),a_j(d+1)]$ summing to $H$, by distributing the slack above the lower endpoints. Use the corresponding internal allocations. A deletion from another group's bundle leaves at most $d-1$ items, each worth at most $c_i$ to observer $i$. Their own value covers $(d-1)c_i$, so all cross-group comparisons hold. If every $c_i$ is zero, all outside bundles are worthless to each observer and any distribution along the internal sequences works. $\square$

The exact sufficient lower bound from this proof is $A(\max(1,D))$, which can be smaller than the stated count bound when private goods are highly valued.

## Applications

* **Four types.** Suppose each agent chooses one private favorite among $P,Q,R$ and ranks the common type $h$ at least as highly as both other private types. A group that ranks $h$ first may also be used, with its private pool empty. Suppose each present private type is chosen by at least one agent. Split copies of each private type as evenly as possible among its group, which is internally EFX. Thus $D=\max_j\lceil |P_j|/n_j\rceil$. For example, if the three private multiplicities each lie between $(d-1)n_j$ and $dn_j$ for their respective groups, with no additional empty group, **every** supply of $h$ is allowed. The orders of the less favored types can be arbitrary.
* **Five agents.** For any nontrivial split, every group has at most four members, so the [four-agent result](https://arxiv.org/abs/2612.45371) and the results for smaller populations give the required internal allocations. One explicit sufficient stock condition uses $D=\max_j |P_j|$ in the theorem. A tighter condition uses the actual internal maximum. With $|P_j|\le n_j$ throughout, take singleton allocations and there is no condition on $H$. This permits arbitrarily many private types and a middle good that different groups rank above different sets of goods.

## Heterogeneous shared items

There need not be a single shared type. For each observer choose a comparison value $c_i\ge0$. Keep the private-pool inequalities and assume that every shared item is worth at most $c_i$ to each observer. A shared item is eligible for group $G_j$ if its value is exactly $c_i$ for every $i\in G_j$. Thus two shared items can differ for agents outside the groups receiving them.

Compute the same internal trajectories with a fictitious good of value $c_i$ to $i$. For a chosen $d\ge\max(1,D)$ let $b_j(d)$ be the last step at which the group has largest bundle size at most $d$. It exists since the size is nondecreasing and the total size eventually exceeds $dn_j$. We have $b_j(d)\ge a_j(d+1)$.

It suffices to assign each shared item to an eligible group, with the count for group $j$ in $[a_j(d),b_j(d)]$. This is an integral flow test. Send one unit from the source through each item to an eligible group, and give the edge from each group to the sink those lower and upper capacities. For a feasible flow use the trajectories at the selected counts and substitute the actual goods in each group. All utilities and deletion comparisons inside the receiving group are unchanged. Outside its group each shared good satisfies the same upper bound as before. Thus cross-group EFX follows exactly as in the theorem.
