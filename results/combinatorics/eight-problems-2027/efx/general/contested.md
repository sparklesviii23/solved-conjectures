# One fewer copy of a favorite type than agents

**Theorem.** Suppose all $n$ agents have strictly positive additive valuations and rank an item $C$ strictly above each of $k$ other goods. There are $n-1$ copies of $C$. If $k\le n+1$, a complete EFX and Pareto optimal allocation exists. There is no bound on the number of types among the other goods, which we call ordinary goods.

This includes the four-residual mixed case of [the three-extra argument](three-extra.md). It also covers larger surpluses. In fact, if $b$ is the smallest size of an ordinary bundle that some agent values strictly above one $C$, the proof works whenever $k-b\le n-1$.

**Proof.** If the whole ordinary stock is worth at most one $C$ to everyone, give it together to an agent attaining equality if possible, otherwise to anybody. Give each other agent a $C$. This is EFX. When equality was possible, everyone covers $C$. Any weak improvement must leave at least one agent without a $C$, and this agent needs every ordinary good by positivity. All other agents must keep exactly one $C$, so there is no strict gain. If equality was impossible, none of the original $C$ holders can give it up and the same conclusion follows.

Otherwise take a size-$b$ ordinary bundle preferred to one $C$ by some agent, and give it to that agent. We have $b\ge2$. Give all others one $C$ each and distribute the remaining $k-b$ ordinary goods one apiece to distinct $C$ holders. Every agent now covers $C$, and $q=k-b+1$ agents strictly exceed it in their own valuation.

In any weak improvement, let $h\ge1$ count the bundles containing no $C$, let $t$ count their ordinary goods, and let $s$ count the agents among these $h$ who strictly exceed $C$. We have
$$
t\ge h(b-1)+s.
$$
Indeed, a strict bundle requires at least $b$ goods, and any ordinary bundle of size below $b-1$ can be enlarged to one of size $b-1$, which by definition is worth at most one $C$ to everyone.

Among the remaining bundles, at most $k-t+h-1$ can strictly exceed $C$. After reserving one $C$ for each, exactly $k-t$ ordinary goods and $h-1$ surplus copies of $C$ are available. Hence
$$
k-b+1\le s+k-t+h-1\le k-h(b-2)-1\le k-b+1.
$$
Equality throughout forces every bundle containing $C$ to have at most one additional good. A bundle without $C$ has size $b$ or $b-1$, so deleting any item yields a bundle worth at most $C$ to everyone. Deletions from the other bundles also leave at most $C$. Thus every weak improvement is EFX. Maximizing welfare among them gives the result. $\square$

## More missing copies

The count also gives a sufficient condition with $n-d$ copies of $C$, where $1\le d\le n$. Keep the same strict preference for $C$ over every ordinary good and the same finite $b$. Suppose $d$ distinct agents can each take a disjoint ordinary bundle of size $b$ strictly beating $C$ or of size $b-1$ tying it, leaving at most $n-d$ ordinary goods unused. Give each other agent one $C$, then allocate the leftover goods singly to distinct such agents. The number strictly exceeding $C$ is exactly $k-d(b-1)$. Now every weak improvement has $h\ge d$ and
$$
k-d(b-1)\le s+k-t+h-d\le k-h(b-2)-d\le k-d(b-1).
$$
The same equality and deletion argument proves EFX and Pareto optimality can be achieved together.

## Heterogeneous items and individual thresholds

In fact the large items need not have equal values, agree in rank, or even be large in every agent's eyes. Partition the goods into $n-d$ distinguished items and $k$ ordinary goods, where $1\le d<n$. Choose a subset $P$ of the distinguished items. We call these items protected because the proof will force them to remain singletons. Take $2\le b\le k+1$, and give each agent a positive threshold $t_i$ that covers both of the following.

* Every distinguished singleton outside $P$.
* Every ordinary bundle of at most $b-1$ goods.

**Threshold criterion.** Suppose some complete assignment gives every agent utility at least $t_i$ and at least
$$
|P|+k-d(b-1)
$$
agents utility strictly above their own threshold. Then a complete EFX and Pareto optimal allocation exists.

**Proof.** The same utility bounds hold in every weak improvement. As before let $h$ count the bundles having no distinguished item, $s$ the strictly above-threshold recipients among them, and $t$ the number of ordinary goods they contain. Positivity and $k\ge b-1$ give $t\ge h(b-1)+s$. In each remaining bundle designate one distinguished item. Such a bundle cannot strictly exceed its recipient's threshold unless its designated item is protected or it contains at least one additional good. Thus
$$
|P|+k-d(b-1)\le s+|P|+k-t+h-d\le |P|+k-h(b-2)-d\le |P|+k-d(b-1).
$$
Equality forces all protected items to be designated, each in a different bundle, with no companions. Each other bundle with a distinguished item has at most one companion. Purely ordinary bundles have size at most $b$. Thus every one-item deletion is worth at most $t_i$ to every observer $i$. Maximize welfare among the weak improvements to obtain Pareto optimality. $\square$

**A matching application.** Suppose every agent values each distinguished item strictly above every set of $b-1$ ordinary goods. Suppose $d$ distinct agents can each take a disjoint set of $b$ ordinary goods worth strictly more to them than any distinguished item. Put $e=k-db$. Match the other $n-d$ agents to the distinguished items maximizing the sum of their values. Draw the same weak-preference arrows as in [the two-extra proof](../two-extra.md), and take the nonempty set $W$ of agents not reached by any path with a strict arrow. If $e\le |W|$, give each of $e$ distinct members of $W$ one leftover ordinary good. In particular **at most one leftover always suffices**, regardless of rankings within the distinguished items.

To check the criterion, let $P$ be the distinguished items assigned outside $W$. For every observer take $t_i$ equal to the largest value they give to a distinguished item assigned within $W$. These thresholds cover all $b-1$ ordinary goods by assumption. Every matched agent weakly covers all items in $W$, strictly for those outside $W$. The $d$ ordinary bundle recipients and the $e$ extra-good recipients are also strictly above threshold. There are exactly $|P|+d+e=|P|+k-d(b-1)$ required strict recipients, as claimed.
