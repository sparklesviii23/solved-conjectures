# EFX with one agent who can choose last

This is a sufficient condition for questions 4 and 8. The argument works with any number of agents and any number of goods. It does not cover all valuation profiles in either question. No claim of priority is made.

## Theorem

Let $n-1$ agents have nonnegative additive valuations. Suppose the goods can be split into a set $H$ of at most $n+2$ goods and an ordered list of blocks $G_1,\ldots,G_s$, each containing one or two goods. Put $G_0=H$. Assume the following inequality for each of the given agents whenever $0\le j<k\le s$ and $h\in G_j$, $g\in G_k$.

$$
v_i(h)\ge v_i(g).
$$

Agents may disagree on the order within $H$ and within every two-good block. Then there is a partition into $n$ bundles such that **any one** can be reserved, with the other $n-1$ bundles still assignable to the given agents without strong envy of any bundle, including the reserved one.

A final agent with any monotone valuation can therefore choose a favorite bundle. This gives a complete EFX allocation, including the comparisons obtained by deleting a good worth zero.

## Proof

Use $n$ labeled bundle slots. For a partition of the goods processed so far, let $d_i$ be the maximum, over all one-good deletions from all nonempty slots, of the value of the remainder to agent $i$. Use zero when all slots are empty. Agent $i$ accepts the slots valued at least $d_i$. Testing one's own bundle as a possible deletion target is harmless by monotonicity.

For every nonempty subset $S$ of the given agents, maintain

$$
|N(S)|\ge |S|+1,
$$

where $N(S)$ is the union of their acceptable slots. This is equivalent by Hall's theorem to being able to reserve any one slot. For $|H|\le n$, initialize with the goods in $H$ in distinct slots, leaving the rest empty. All deletion values are zero, so the condition holds.

For $|H|=n+1$, let the $n-1$ agents each pick a favorite remaining good from $H$ in any fixed agent order. Put those goods in distinct slots and the two unpicked goods together in the last slot. Each agent weakly prefers their pick to either leftover item, so accepts their singleton. All agents also accept the pair, which is the only slot with potentially positive deletion value. Thus every coalition has its own slots plus the pair.

For $|H|=n+2$, initialize using [the sharp bound for reserving a slot](reserve-boundary.md). Its proof uses only monotonicity on the initial goods.

Take a matching of all $n-1$ agents to acceptable slots with maximum total assigned value. Let $x$ be its unmatched slot. No agent prefers $x$ to their match, since such an agent could switch to $x$ while preserving acceptability and increasing the total. We will also use the maximality of the total to process pairs.

**One-good step.** Add a good $g$ to slot $x$, assuming each given agent $i$ values every old good there at least $v_i(g)$. Consequently the largest new deletion value there equals the **old** value $v_i(x)$, including the case of an empty slot. The updated threshold is exactly

$$
d'_i=\max\{d_i,v_i(x)\}.
$$

Every matched edge survives since its value exceeds or equals both operands. Now fix nonempty $S$. If a member of $S$ accepts the enlarged $x$, the matched slots for $S$ together with $x$ give at least $|S|+1$ neighbors. Otherwise each member has unchanged threshold, because $v_i(x+g)\ge v_i(x)$ and rejection implies $d_i>v_i(x+g)$. No old edge for $S$ disappears. In either case the invariant follows.

This handles a one-good block. More generally, the same Hall argument works for enlarging $x$ by a set of goods whenever the matched agents all cover all deletions of the enlarged slot. In fact, a member who rejects the enlarged slot has a threshold determined by a different slot, so loses no acceptances.

**Two-good step.** At the start of the block $\{g,h\}$, let $M$ be the maximum-total-value accepting matching and $x$ its free slot.

* If nobody would strictly prefer either $x+g$ or $x+h$ to their match, put both goods in $x$. Every deletion of the resulting bundle is bounded in value by one of $x+g,x+h$, since any old good is worth at least each of the additions. The preceding Hall argument applies.
* Otherwise, suppose without loss that someone would prefer $x+g$. Put $g$ into $x$ by the one-good step. Every match in $M$ survives and the envious agent can switch to $x+g$. Hence the new maximum total over accepting matchings strictly exceeds the old one. A new maximizing matching cannot leave slot $x$ empty. If it did, it would use only unchanged slots and it would have been acceptable before adding $g$, since thresholds never decreased. Its higher value would contradict maximality of $M$. The newly unmatched slot $y$ therefore differs from $x$. All goods in $y$ are from earlier blocks. Put $h$ there by the one-good step.

After all goods are processed, reserve the final agent's favorite slot and apply Hall's theorem to the rest. The last agent has no envy, and all others are assigned acceptable slots. $\square$

## Consequences

* With five agents, four can disagree arbitrarily on the values and ranking of up to seven leading goods, provided those goods are above an ordered sequence of two-good blocks for each of the four, with arbitrary disagreements inside the pairs. The fifth agent is unrestricted. The tail length is unbounded.
* With four good types, suppose two types together have at most $n+2$ copies, each of the first $n-1$ agents weakly prefers either of those types to both remaining types, and those agents agree on the order of the remaining two. The theorem applies, regardless of disagreement on the leading types, magnitudes of values, or the preferences of the last agent.
* Any initial partition with the Hall condition can replace the singleton initialization if all its goods weakly dominate the remaining blocks to every given agent. This permits combining a separate finite check on the initial goods with an arbitrarily long tail.

# Two groups with opposite rankings

**Theorem.** Suppose the agents are divided into two nonempty groups $A,B$, and the goods are indexed $1,\ldots,m$. All agents in $A$ weakly prefer earlier items. All agents in $B$ weakly prefer later items. The nonnegative additive valuations may otherwise vary independently. Then a complete EFX allocation exists.

In particular, for five agents this includes the split into three agents with one ranking and two agents with the reverse ranking, without any restriction on the magnitudes of their values. For four types, any number of agents can be in either group.

## Proof

Independently run the following procedure for $A$ in increasing index order and $B$ in decreasing index order. Keep an EFX allocation of the goods processed so far within the group. In the graph where an agent points to every agent whose bundle they strictly prefer, remove directed cycles by giving each participant the next bundle on the cycle. This strictly increases participants' own values without changing the collection of bundles, so preserves EFX and terminates. Choose a vertex with indegree zero. Its bundle is unenvied by the whole group. Give the next good to that vertex. As every current good is at least as valuable as the new good to each group member, the highest value of any deletion from the enlarged bundle is its previous value. Consequently EFX is preserved. Start with empty bundles.

For each cut $j$, let $L(j)$ be the largest number of goods in a bundle for $A$ after processing $1,\ldots,j$. Let $R(j)$ be the largest number in a bundle for $B$ after processing $m,\ldots,j+1$. Use one fixed run for each group so that $L$ rises and $R$ falls by at most one per step. The difference $L-R$ starts nonpositive and ends nonnegative.

If $L(j)=R(j)=d$ for some cut, use that cut. When $d>0$, any agent values their own share at least as much as some $d-1$ goods on their side, by internal EFX against a largest bundle. This holds even if they hold that bundle. Every good on their side is worth at least every good on the opposite side to them. Hence they also cover all deletions from opposite bundles. The case $d=0$ is immediate.

Otherwise the difference jumps from $-1$ to $1$ between $j$ and $j+1$. Write $g=j+1$. Excluding $g$, the two partial allocations on $1,\ldots,j$ and $m,\ldots,j+2$ have equal largest bundle size $d$. In each run the next step adds $g$ to a bundle of size $d$, because both maxima would increase. After the cycle eliminations just before that step, each such bundle is unenvied. Every agent $i$ therefore has own value at least $d\,v_i(g)$ in their respective run.

Give $g$ to the chosen recipient in $A$ only. Internal EFX persists. Every agent in $B$ values each remaining good of an opposite bundle at most $v_i(g)$, and after one removal there are at most $d$ such goods. Every agent in $A$ has the analogous bound for bundles in $B$, and their own value did not fall. This proves EFX also in the skipped case. $\square$

## A version with disagreement on both ends

Let $U,V$ be disjoint sets of goods. Between them place a list $g_1,\ldots,g_s$. Agents in $A$ rank these blocks as $U$ first, the list in forward order, then $V$ last. Agents in $B$ rank $V$ first, the list in reverse order, then $U$ last. There need be no consensus at all within $U$ or $V$. Start with any internal EFX allocations of $U$ to $A$ and $V$ to $B$ and perform the same two runs on the list. The argument works unchanged when the initial and final differences bracket zero.

One explicit sufficient test for bracketing is

$$
\max_{i\in A}|X_i^U|\le \left\lceil\frac{|V|+s}{|B|}\right\rceil,
\qquad
\max_{i\in B}|X_i^V|\le \left\lceil\frac{|U|+s}{|A|}\right\rceil .
$$

Indeed each right side is a lower bound for the largest bundle when the opposite group has processed the whole list. In particular, if $|U|\le |A|$ and $|V|\le |B|$, injective starting allocations work whenever $s\ge1$. With no middle goods and both starting allocations injective, EFX is automatic. This covers two arbitrary rankings on a leading block of up to two goods for the two-agent group in a three-plus-two split, and likewise for up to three goods in the other group.
