# Adding a pair with one unrestricted observer

**Theorem.** Let $X$ be any EFX allocation of some goods to $n$ agents with nonnegative additive valuations. Suppose all agents except possibly $p$ value every allocated good at least as highly as each of two new goods. Then there is a complete EFX allocation including the two new goods and giving each agent at least their old utility. There is no common ranking requirement within the pair. The exceptional agent may rank either or both new goods above arbitrary old goods.

This is an extension theorem for ordinary EFX. It requires no Hall surplus for the starting partition. In particular it works from any initial EFX allocation, including one where no bundle could have been freely reserved for another chooser.

**Proof.** Call the new goods $g,h$ so that $v_p(g)\ge v_p(h)$. Insert $g$ by the [one-good lemma](tail.md) and eliminate strict envy cycles. Write $U+g$ for the only slot containing a new item. Every agent covers every deletion from $U+h$ because all observers except $p$ already cover $U$, and to $p$ the replacement of $g$ by $h$ cannot raise any deletion value.

As usual, an envy arrow points to the owner of a strictly preferred bundle. Each agent is reachable along arrows from an indegree-zero root. A path shift gives each earlier vertex the old bundle of its successor, leaving the old root bundle available for modification and assignment to the endpoint. Paths of length zero are permitted.

If $p$ can be reached from a root other than the owner $s$ of $U+g$, insert $h$ there by the one-good argument. At this root all previously assigned goods dominate $h$ for every ordinary observer. If $p$ is the only objector, use the path to give the enlarged bundle to $p$.

So assume $s$ is a root and $p$ is reachable only from $s$. If no ordinary observer objects to adding $h$ at $s$, use the same path argument. Otherwise some ordinary observer $q$ strictly prefers $U+h$ to their own bundle. Indeed, deleting $h$ or any good of $U$ is covered by the unenvied $U+g$.

If $s$ reaches $q$, assign $U+h$ to $q$ by the path shift, temporarily releasing $g$. This strictly improves total utility and preserves EFX by the initial deletion observation. Everyone still covers $U+g$ in full since that bundle was unenvied just before the shift. Eliminate strict envy cycles. Choose a root reaching $p$ and insert $g$ there. If this root holds $U+h$, ordinary observers cover all the deletions because $U+g$ is still covered and $U+h$ is unenvied. At any other such root, all old goods dominate $g$ for ordinary observers. In both cases only $p$ can object and the path resolves its objection.

Finally suppose $s$ cannot reach $q$. Choose another root $t$ reaching $q$, with bundle $V$. If nobody objects to adding $h$ there, do so. Otherwise $p$ is the only possible objector and strictly prefers $V+h$ to their own bundle. Thus $p$ also strictly prefers $V+g$. Give $V+g$ to $p$ and $U+h$ to $q$, shifting along paths $s\leadsto p$ and $t\leadsto q$. The paths are disjoint, since an intersection would allow $s$ to reach $q$. All participants gain strictly. The initial observation covers deletions from $U+h$, and the unenvied $V$ covers ordinary observers' deletions from $V+g$. Agent $p$ now owns the latter. This completes the proof. $\square$

**Use with several blocks.** Delete successive one- or two-item blocks that all but at most one agent rank weakly below the remaining goods. Whenever the head admits EFX, restore blocks in reverse order. The exceptional agent can be different at each step. For five agents one may therefore start from any of the head classes in this project and append indefinitely many pairs, with four agents agreeing only on the comparison against earlier blocks at each step. This also applies to four types when two singleton lower goods are ranked below the other two types by all but one agent, with arbitrary multiplicities and opinions on the two higher types.

## Different exceptional agents for the two goods

Suppose now that every old good is worth at least $g$ to everyone except possibly $p$, and at least $h$ to everyone except possibly a **different** agent $q$. Eliminate strict envy cycles in the old allocation. One can complete without loss under either of the following tests.

* In the old strict envy graph there are vertex-disjoint paths from distinct roots to $p,q$ respectively.
* There is a root $s$ reaching $p$ whose bundle $U$ is worth to $q$ at least as much as every one-good deletion from every old bundle. Exchanging $(g,p)$ and $(h,q)$ is allowed.

For the first test use the two separate one-good path insertions. The paths are disjoint, and the previous utilities of all agents other than the respective exceptional agent cover every deletion from each modified slot.

For the second test, the preceding theorem covers the case when either exception is unnecessary. Hence we may assume that $p$ prefers $g$ to $h$, and $q$ prefers $h$ to $g$. Insert $g$ at $U$ by the path to $p$ and eliminate strict envy cycles. Write $a$ for the current owner of $U+g$.

If a root other than $a$ reaches $q$, use it for the one-good insertion of $h$. Otherwise $a$ is a root and reaches $q$. Suppose $q$ strictly prefers $U+h$ to their current bundle. Give $U+h$ to $q$ by the path from $a$, releasing $g$. Every other agent covers its deletions since $U$ originally was unenvied and every old good was at least as valuable as $h$ to that agent. Everyone still covers $U+g$ since that bundle was unenvied just before the shift. Eliminate strict envy cycles and insert $g$ at a root reaching $p$. If that root holds $U+h$, all observers other than $p$ cover deletions from $U+h+g$ by coverage of $U+g$ and the unenvied $U+h$. Here deleting an old item is bounded by $U+h$ since $g$ ranks below old goods for all observers except $p$. At every other root only $p$ can object as well, so insertion works.

It remains that $q$ covers $U+h$. At any other root with bundle $V$, adding $h$ is safe. For $q$, deleting an old item leaves at most the value of $U+h$ by the test. Deleting $h$ is safe because $V$ is unenvied. Every other agent covers all deletions by the same comparison with $V$.

If there is no other root, $a$ reaches everyone. If adding $h$ to $U+g$ is safe, we are done. Otherwise some agent other than $q$ strictly prefers $U+h$ or $q$ objects to a deletion of an old item. In fact the latter cannot occur. For $q$ deleting any old item leaves at most $U+h$, since every old item ranks at least as highly as $g$. The same bound holds for all agents other than $p$, and for $p$ deleting an old item leaves at most $U+g$. Hence some agent $j\ne q$ strictly prefers $U+h$. Give that slot to $j$ by a path from $a$, releasing $g$. Everyone covers its deletions by the old bound on $U$ for ordinary observers and the assumed coverage of $U+h$ for $q$. As before everyone still covers $U+g$ and the released good can now be inserted at a root reaching $p$. $\square$

For example the second test holds for every graph when every observer values each old bundle at least as much as every deletion from any old bundle. This permits $n$ arbitrary old slots of the same size $d$ if each agent values their least old good at least $(d-1)/d$ times as highly as their best old good. The exception for each of the two new goods permits its value to be arbitrarily high for the corresponding agent.
