# Completing EFX when one observer can disagree at each step

All valuations here are nonnegative and additive. Deletions include even goods of zero value.

## Insertion lemma

Let $X$ be any partial EFX allocation. Let $g$ be unassigned. Suppose that for all agents except possibly one designated agent $p$, every previously assigned good is worth at least $g$. Then one can allocate $g$, retaining EFX and weakly improving every agent's utility. The designated agent's ranking is unrestricted.

Draw an arrow from an agent to each agent whose bundle they strictly prefer. Rotate bundles along directed cycles until no such cycle remains. This terminates by finite strict improvements, and preserves EFX because only the owners of the bundles change, with no loss to any agent. Choose an indegree-zero vertex $s$ with a directed path to $p$, which exists by tracing incoming arrows backwards in this finite acyclic graph. The path may have length zero.

Enlarge the bundle of $s$ by $g$. For each other observer than $p$, every deletion from that enlarged bundle is worth at most the old value of the bundle of $s$, which was unenvied. If $p$ accepts the resulting allocation we are done. Otherwise $p$ strictly prefers the enlarged bundle to their current bundle. In particular $s\ne p$. Give the enlarged bundle to $p$ and each earlier agent on the path the old bundle of their successor. Everyone on the path strictly gains. The only possible objection to a deletion from the enlarged bundle came from $p$, who now holds it. All old deletion inequalities still hold. This proves the lemma.

## Applications

1. **Four types, any population.** If at least $n-1$ agents rank the same type weakly last, remove its entire supply. Apply the three-type EFX theorem ([Song](https://arxiv.org/abs/2612.43424) or [Zgonnik, Davidiuk and Ignatiev](https://arxiv.org/abs/2612.48045)) to the rest. Insert the removed copies in any order. The other three types need not have a common order.
2. **Five agents, unbounded number of goods.** Remove a good ranked weakly last by at least four of the agents among the currently present goods. Repeat whenever possible. The four agents can be different at each step. If the remainder has any known EFX solution, one can restore all the removed goods in reverse order. For example, the remainder can have at most three types or satisfy one of the conditions in [the ranking note](README.md).
3. **A necessary condition on minimal counterexamples.** In any counterexample with the fewest goods for the given number of agents and type bound, every good must be valued strictly above some other good by at least two agents. In a four-type counterexample, after also using the favorite-layer reduction of [Zgonnik, Davidiuk and Ignatiev](https://arxiv.org/abs/2612.48045), at least one type is strictly scarce relative to a choice of favorites and no type has as few as one dissenting agent at the bottom.

For the minimality argument one can remove one physical copy. If the smaller problem has an EFX allocation, all ordinary agents rank the removed copy weakly below every remaining good, so the lemma applies. For favorite layers, one can remove and later restore a simultaneous feasible selection of one favorite per agent. Upon removing an old item in the comparison, both extra favorites preserve the old inequality. Upon removing the new favorite, the observer's own favorite covers the value of any old deletion used in the original inequality.

## Inserting a block with many disagreements

**Theorem.** Let $K$ be a nonempty finite set of goods. For each agent $i$ write $M_i=\max_{g\in K}v_i(g)$. Suppose every good outside $K$ is worth at least $M_i$ to each $i$. Draw the bipartite graph on agents and individual goods of $K$, drawing $ig$ when $v_i(g)<M_i$. Suppose each nontrivial connected component is a star, with its center on either side of the graph. Every EFX allocation of the goods outside $K$ extends to a complete EFX allocation without loss of utility to anyone. Bundles may change.

For example, each agent may have a personal low good in the block and tie all others, with no bound on how many agents share a personal low good. Alternatively, each agent can have arbitrarily many low goods at arbitrary values, provided these sets of low goods are disjoint between agents. The theorem permits mixtures in separate components. Different blocks satisfying the theorem can be processed in descending order.

**Proof.** Among all EFX allocations of every outside good and any subset of $K$ that give each agent at least their initial utility, choose an allocation $X$ maximizing total utility and, subject to that, the number of goods used. Suppose some $g\in K$ is unused. Form the directed envy graph as above. It is acyclic by maximality. For each vertex with an incoming arrow choose just one such arrow. This gives a forest directed from roots to descendants. Write $r(i)$ for the root of the tree of $i$. Every root bundle $X_s$ is unenvied by every agent, even in the original graph.

At every root $s$, adding $g$ to $X_s$ would violate EFX by maximality. Consequently some agent strictly prefers a proper subset of $X_s+g$ to their own bundle. This subset must contain $g$. Consider also a fictitious item $*$ worth $M_i$ to agent $i$. Replacing $g$ with $*$ preserves that strict preference. For either choice $z=g$ or $z=*$, take an inclusion-minimal $Y_s\subsetneq X_s$ for which some agent $p_s$ strictly prefers $Y_s+z$ to their current bundle. This comparison uses each agent's own values. We have two useful properties.

* Every one-good deletion from $Y_s+z$ is covered by every agent's old utility. For deletion of $z$, use that $X_s$ was unenvied. For deletion of any other good, use minimality.
* Every good $h$ in $X_s\setminus Y_s$ satisfies $v_{p_s}(h)<v_{p_s}(z)\le M_{p_s}$. Otherwise the agent could not strictly prefer $Y_s+z$ when they did not envy $X_s$. In particular, all omitted goods are in $K$, and each is a graph neighbor of $p_s$.

We now fix which $z$ to use at each root. At most one agent $a$ is adjacent to $g$ and also to another good. Indeed, if $g$ has two or more neighbors, all its neighbors have degree one by the star assumption. If $a$ exists, use $z=g$ at the root $r(a)$. Use $z=*$ at every other root. At each root fix the resulting $Y_s,p_s$ and one omitted good $h_s$.

Make a directed graph on roots, sending $s$ to $r(p_s)$. Choose a directed cycle, allowing a loop. The agents $p_s$ for the roots on the cycle are distinct, since their destination roots are distinct. Their respective paths from $r(p_s)$ to $p_s$ in the forest are disjoint. We will give each $p_s$ a modified bundle $Y_s+b_s$. On each forest path, each agent before its endpoint takes their successor's old bundle. Thus the old bundles freed up for modification are exactly the cycle roots' bundles. This also describes a path of length zero.

The new goods $b_s$ can be chosen as follows.

* At a root using $z=g$, use $b_s=g$.
* For a loop using $z=*$, also use $b_s=g$. In this case $p_s$ is adjacent to $h_s$ and cannot be adjacent to $g$. Otherwise it would be the special agent $a$, and the loop would be at $r(a)$, which uses $z=g$. Thus $v_{p_s}(g)=M_{p_s}$.
* For a cycle of length at least two, at every root using $z=*$ choose $b_s=h_t$, where $t=r(p_s)$ is the next root on the cycle. This good has value $M_{p_s}$ to $p_s$. In fact, if $p_s$ were adjacent to $h_t$, the four distinct vertices $h_s,p_s,h_t,p_t$ would give a path of length three in a star, which is impossible.

In each case distinct physical goods are used. The assigned $b_s$ is as valuable to $p_s$ as the designated $z$, and is worth at most $z$ to every agent. Thus all path participants strictly gain and all new deletion comparisons are covered by old utilities. Old comparisons remain valid. All outside goods are still allocated, since omissions belong to $K$. Unused omitted goods can be returned to the unassigned pool. This contradicts maximality of total utility and proves the theorem. $\square$

As an example for four types, suppose $A$ and $B$ are arbitrary higher types, and $C,D$ are singleton lower types. Every agent can rank $C,D$ either way. Any EFX allocation on $A,B$ can be extended without utility loss. For five agents, the block theorem also allows five distinct equally ranked low-tier goods with each of the five agents strictly devaluing a different one. No good in that block would be eligible for the one-dissenter insertion.

## A second dissenter

**Theorem.** Consider any EFX allocation $X$ of all goods except one good $g$. Among the old goods let $H$ consist of copies of one type $h$, all weakly least valuable among the old goods to every agent. Suppose every agent ranks $g$ weakly below every old good outside $H$. At most two agents may rank $g$ strictly above $h$. If two do so, suppose at least one of them values $g$ at most twice as highly as $h$. Then one can complete the allocation with no utility loss.

This includes four types $A,B,h,g$ with singleton $g$, arbitrary stocks of $A,B,h$, and no agreement needed on the relative ranks of $A,B$. The condition uses one copy of $g$ and allows arbitrarily many copies of $h$. In contrast with the block theorem, many agents can prefer $h$ to $g$, while two prefer $g$ to $h$.

**Proof.** By the one-dissenter lemma we may assume that there are two dissenters $p,q$, with $v_q(g)\le2v_q(h)$. Among EFX allocations retaining all goods outside $H\cup\{g\}$ and losing no utility from the starting allocation, maximize total utility and then the number of goods used. Write $X$ for this maximizer and use the envy forest of the preceding proof.

Suppose $h$ is unassigned. If any root lacks $g$, one can add $h$ there since all old goods of that root have value at least $h$ to all agents. Otherwise there is exactly one root $r$, holding $g$. Either adding $h$ there is safe, or some agent strictly prefers $X_r-g+h$ to their own bundle. Every deletion from $X_r-g+h$ is covered by $X_r$ since every remaining old good is worth at least $h$. Shift the path from $r$ to that agent and give the modified bundle to the agent. This strictly improves total utility while leaving only goods from $H\cup\{g\}$ unassigned, a contradiction.

Thus all copies of $h$ are allocated. Suppose $g$ is unassigned. Adding $g$ at any root must violate EFX by maximality, so every root contains a copy of $h$ and for each root $s$ at least one dissenter strictly prefers
$$
Z_s=X_s-h+g
$$
to their current bundle. In fact deletion of $g$ or of any other old type is covered by the old unenvied bundle.

If $p$ strictly prefers $Z_s$, choose $p$ as the recipient for $s$ and remove as many copies of $h$ as possible while retaining that strict preference. Otherwise choose $q$ and remove exactly one copy. Every resulting bundle is safe under all one-good deletions. Indeed, the non-dissenters cover $Z_s$ itself, $q$ cannot strictly prefer a bundle missing two copies of $h$ to their own, and $p$ either does not prefer $Z_s$ or is covered by maximal removal. Deleting any good other than $h$ is covered by $X_s$.

If the chosen recipient is in the tree of $s$, shift the path as in the block proof and assign the resulting bundle to the recipient. This leaves only copies of $h$ unassigned and strictly improves utility, contradicting maximality. If no such choice occurred, the roots of $p$ and $q$ are distinct. At $s=r(q)$ the recipient must be $p$, and at $t=r(p)$ it must be $q$.

Give $p$ the indicated reduced bundle from $s$ with $g$, and give $q$ the bundle $X_t+h$, using one of the removed copies. The latter is worth at least $Z_t$ to $q$ by the factor-two hypothesis, and all its deletions are covered by $X_t$ to all agents. Shift each of the disjoint paths from $s$ to $q$ and from $t$ to $p$ as before. Both recipients gain strictly. Any remaining copies of $h$ may be left unassigned, so this again contradicts maximality. $\square$

## Arbitrary three-good blocks

**Theorem.** Let $K$ consist of three goods. Every agent weakly prefers every outside good to every member of $K$. Then any EFX allocation of the outside goods extends to a complete EFX allocation with no utility loss. There is no restriction on the population, the rankings within $K$, or any value ratios.

**Proof.** Keep the bundles of outside goods as fixed, labeled slots. Slots can change owners, and can receive goods from $K$. Call a slot occupied if it has at least one member of $K$. A root is the owner of an unenvied slot in the strict envy graph. Paths may have length zero. All cycle eliminations in this proof use only strict envy.

Two elementary facts will be useful.

1. An unassigned member of $K$ can be put in an unoccupied root slot. This preserves EFX because the old slot covers all one-good deletions.
2. Suppose a slot has outside contents $U$ and just one member $g$ of $K$. Replacing $g$ by any $k\in K$ gives a bundle whose deletions are covered by all old utilities, even if the slot was envied. This follows since $U$ is covered by EFX and dominates every deletion from $U+k$. If the old owner can reach someone strictly preferring $U+k$ to their own bundle, the owner can initiate a path shift giving the endpoint $U+k$. The shift strictly improves total utility and loses no individual utility.

**A protected slot.** Suppose two distinct slots are occupied, each with a single member of $K$, and $k$ remains to be allocated. If a root with contents $U+g$ can reach an agent strictly preferring $U+k$, use fact 2. Now $g$ is unused, but everyone still covers $U+g$ because this slot was unenvied. Thus after eliminating any strict envy cycles one can insert $g$ if this same slot is a root. Indeed, the deletions from $U+k+g$ are bounded by $U+k$ or $U+g$. An unoccupied root also finishes the job. Otherwise the other occupied slot is the unique root, so it reaches everyone. Either add $g$ there, or use fact 2 at that slot to replace its member of $K$ by $g$ and release a different good. Again the newly released good is covered together with the outside contents of the slot releasing it. Repeat. Every replacement strictly improves total utility, so this process terminates.

**Choose an optimal one-good start.** Among all EFX allocations respecting the fixed slots, retaining every agent's initial utility or more, and using exactly one member of $K$, choose $X$ maximizing total utility. Such a start exists by eliminating envy cycles initially and using fact 1. Its strict envy graph is acyclic. Write $U+g$ for the occupied slot, $s$ for its owner, and $h,k$ for the remaining goods.

If two unoccupied roots exist, add $h,k$ to them separately. If no unoccupied root exists, the occupied slot is the unique root, so it reaches everyone. Adding $h$ there must be safe, since otherwise someone would strictly prefer $U+h$ and fact 2 would contradict optimality of $X$.

For this last case, among EFX allocations respecting the slots, using exactly two members of $K$ together in one slot, and giving every agent at least their utility in $X$, maximize total utility. There are no envy cycles. An unoccupied root allows completion. Otherwise only the occupied slot is a root, and it reaches everyone. If adding the last good there were unsafe, the minimal-subset argument of the block proof would allow a path shift giving a strictly preferred reduced bundle containing the new good. Only members of $K$ could be dropped, and at least one would be dropped. The resulting allocation would have strictly higher total utility, contradicting either maximality for two goods in one slot or optimality of $X$ for one good. Thus this case is finished.

**Exactly one unoccupied root.** Denote this slot by $V$ and its owner by $t$. From the same $X$ form $Y_h$ by adding $h$ to $V$ and eliminating strict envy cycles. Form $Y_k$ independently in the same way using $k$. We prove that at least one of the two branches can be completed without loss.

For either branch $Y_b$, $b\in\{h,k\}$, let $e_b$ be the final owner of $V+b$. The change of owners from $X$ to $Y_b$ consists of a single directed path $P_b$ in the strict envy graph of $X$ from $t$ to $e_b$. Each earlier vertex gets its successor's original slot. To see this, decompose the permutation of slots into cycles. Each agent receiving a different old slot other than $V+b$ strictly improved from $X$ by the cycle eliminations. Consequently a nontrivial permutation cycle avoiding $V$ would have been a strict envy cycle in $X$, which is impossible. The cycle involving $V$, with its closing edge removed, gives exactly the claimed path. If $V+b$ stays at $t$, use the length-zero path.

We record two reachability observations.

* Every agent reachable from $e_b$ in $Y_b$ is reachable from $e_b$ in $X$. Indeed a path starting there cannot enter $P_b$ again. Up to such a first entry, its edges into unchanged slots also hold in $X$, by nondecreasing own utilities. An entry to an earlier vertex of $P_b$ would give an edge in $X$ to that vertex's successor on $P_b$, creating a cycle back to $e_b$. Use a simple path so there is no return to the start.
* If $V+b$ is unenvied in $Y_b$ and $s$ cannot reach $e_b$ in $X$, then $s$ is outside $P_b$, still holds $U+g$ in $Y_b$, and every agent reachable from $s$ in $Y_b$ is reachable from $s$ in $X$. Again a first entry to an earlier vertex of $P_b$ would give reachability of $e_b$ in $X$ via its successor. An entry to $e_b$ itself is ruled out since $V+b$ is unenvied.

Suppose neither branch finishes by fact 1, adding its last good at a root, or using the protected-slot argument. Then in each branch both occupied slots must be roots. Otherwise the unique root would reach everyone and either admit the last good or allow a replacement as in fact 2. Moreover in $Y_h$ someone strictly prefers $U+k$ to their own bundle. Otherwise $k$ could be added at $U+g$. Such an agent cannot be reachable from the owner of $U+g$, by the protected-slot argument, so must be reachable from $e_h$. By the first reachability observation this agent is reachable from $e_h$ also in $X$. The agent strictly prefers $U+k$ to their bundle in $X$ since their utility did not decrease. Hence $s$ cannot reach $e_h$ in $X$, or fact 2 in $X$ would strictly improve the optimal one-good start. Symmetrically $s$ cannot reach $e_k$ in $X$.

Finally in $Y_h$, some agent $j$ strictly prefers $V+k$ to their own bundle, since otherwise $k$ can be added at $V+h$. By the protected-slot argument $j$ is not reachable from $e_h$, so is reachable from $s$ in $Y_h$, and hence in $X$ by the second reachability observation. But $V+k$ is unenvied in $Y_k$. Agent $j$ therefore strictly improved from $X$ to $Y_k$ and must belong to $P_k$. Thus $s$ reaches $j$ and then $e_k$ in $X$, a contradiction. $\square$

**Consequences.** For five agents one can peel off ordered blocks of up to three goods at a time, with arbitrary disagreements within each block. A pair works by the star theorem. Any EFX result can be used on the remaining head, for example the three-type theorem. For four types and any population one can take a low tier with two copies of one type and one copy of another. The two higher types can have unrestricted stocks.
