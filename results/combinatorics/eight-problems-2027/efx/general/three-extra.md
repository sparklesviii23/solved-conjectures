# Three extra goods and at most three types

**Claim.** With at most three types and at most $n+3$ goods, strictly positive additive valuations admit a complete EFX and Pareto optimal allocation. This is a proposed computer-assisted proof, with an exhaustive finite step below.

One agent is immediate. For two, normalize both total values to one and maximize the minimum own utility, breaking ties by total welfare. This is Pareto optimal. If agent $i$ strongly envies $j$, the old value of $i$ is strictly less than one half. Transferring the item witnessing strong envy to $i$ creates two bundles both strictly above that old value to $i$. Let $j$ choose first, securing at least one half. This contradicts maximality of the minimum. We may thus take $n\ge3$.

We use the initial matching and counting lemma from [the two-extra proof](../two-extra.md). All valuations are strictly positive and additive. The number of agents is arbitrary. With three extra goods and at most three types, choose the welfare-maximizing one-good assignment and define $W$ there as in that proof. Give the three unused goods to three different members of $W$ if $|W|\ge3$. The counting lemma proves that all weak Pareto improvements are EFX, so maximizing welfare among them suffices.

Otherwise let $R$ be the goods of $W$ and the three unused goods. Every assigned agent outside $W$ strictly prefers their own item to every individual item of $R$. Hence $R$ contains the **entire stock** of each type occurring in it. The cases $|W|=1,2$ give respectively four or five residual goods. This observation alone proves the result with any number of types whenever no subset of the stocks sums to four or five.

## Five residual goods of one type

Suppose $|W|=2$ and $R$ consists of five copies of $A$. Replace four by two tokens, each valued as $2A$. Initially give the two agents of $W$ one token each and retain everyone else's original assigned good. Every agent now strictly exceeds the value of $A$. Improve the matching of these $n$ assigned goods to maximum welfare subject to those initial utility lower bounds. The single unused $A$ is strictly less valuable to everyone than their new assignment. No weak improvement of the matching can strictly improve anyone. Thus the same initial-matching argument gives a nonempty source set with no incoming arrows except ties within it. Add the unused $A$ to any member as in the one-extra proof. Every weak improvement in the token instance is EFX.

Expand the tokens. Every weak improvement in the original instance has no singleton $A$, since everyone strictly exceeds its value. Five $A$'s must therefore contain two disjoint pairs within bundles. Otherwise, among at most three nonsingletons, the only possible distribution would be $3,1,1$, requiring at least four extra goods. Collapse two disjoint pairs back into tokens. The result is a weak improvement in the one-extra instance. There is only one two-item bundle there, and it must contain the remaining $A$ because singletons of that type are impossible. If it contains a token, the corresponding triple $3A$ has maximum deletion value exactly $2A$, already covered. Any singleton token expands into a pair whose deletion value everyone covers strictly. Thus every weak improvement after expansion is EFX. A welfare maximum among those improvements is Pareto optimal.

## Five residual goods of two types

Write the stocks as $(a,b,n-2)$ on $A,B,C$, with $(a,b)$ either $(4,1)$ or $(3,2)$. Every agent outside $W$ prefers $C$ strictly to both residual types. At least one member of $W$ does too. Indeed any agent outside $W$ ends a path containing a strict arrow, and all arrows between agents outside $W$ are ties since they hold the same good. No strict arrow enters $W$ and there is no return from outside to $W$. Consequently some member of $W$ has a strict arrow to the outside, and this member already weakly covers all individual residual goods. Call a row with $C$ strictly highest an ordinary row. There is at most one other row.

### A special case

Suppose $a=4$ and everyone values $B$ at least as highly as $3A$, with one exceptional row $s$ valuing $B$ at least as highly as $C$. Give $s$ the singleton $B$, give one ordinary agent $4A$, and give all others a singleton $C$. The allocation is EFX. Every weak improvement must give someone only $A$ since there are $n-1$ other items. All ordinary agents require strictly more than $3A$. If $s$ does too, every improvement has $4A$ together, so is EFX.

Suppose $s$ values $B$ exactly as $3A$. If some ordinary agent values $B$ at least as highly as $4A$, choose them as the original recipient of $4A$ and then swap this bundle for $s$'s $B$. Everyone now strictly exceeds $3A$, so the argument above applies. Otherwise in a weak improvement with a pure triple of $A$ at $s$, the $B$ cannot be a singleton. Even the ordinary agent initially holding $4A$ would lose by taking $B$. Hence the remaining bundles are $A+B$ and singletons $C$. These are EFX since everyone covers both $A$ and $B$. In each case taking a welfare maximum among the indicated improvements gives Pareto optimality.

### Finite reduction with no population bound

All other cases are checked by [five-residual.cpp](five-residual.cpp). The checker seeks allocations in which every agent strictly exceeds both residual singletons. Therefore no weak improvement has a residual singleton. Since there are three extra goods, there are only two possible patterns of nonsingletons.

* A pair and a triple, both consisting entirely of residual goods.
* Three pairs, two consisting entirely of residual goods and the third containing one $C$ and one residual good.

All other bundles must be singleton $C$. These patterns are precisely the shapes enumerated in the checker. For any proposed allocation the checker verifies EFX, then excludes Pareto improvements. There is one sufficient shortcut. If three agents get strictly more than $C$, all agents exceed the residual singletons, and the counting lemma with $L=R\cup\{\text{all copies of }C\}$ applies provided all agents cover $C$. For clarity, this latter condition holds here because three such agents occupy all three nonsingleton roles and all other agents have $C$. Every weak improvement is EFX, so a Pareto optimal choice can be made.

All comparisons use only the order of the singletons, the residual pairs and triples within the stock bounds, and the pairs $A+C,B+C$. To see why integer representatives suffice, subdivide the positive orthant of row values using every equality between these bundle values. In the closed cone of any resulting relatively open face, every extreme ray is cut out by two independent active normals, including coordinate normals when relevant. Entries are bounded in absolute value by three, so the primitive nonnegative ray has coordinates at most $2\cdot3^2=18$ by the cross product formula. Select linearly independent rays spanning the face. The sum of these at most three rays satisfies every required equality and every required strict inequality. Indeed a supporting form vanishing on all chosen rays would vanish on the entire face. This sum is a positive integer representative in $[1,54]^3$. Exact ties are therefore covered by enumerating that box and deduplicating by the complete weak order. The special-case comparison $B$ versus $3A$ is included.

A node has a list of explicit agents and a set of possible additional ordinary rows with unlimited multiplicities. At least three agents are made explicit, initially including the exceptional row if present. In the hand case above, if the exceptional row satisfies $B\ge3A$, we need only consider profiles with at least one ordinary row violating $B\ge3A$, so expose the first such row in a fixed order. Repetitions of an exposed row are always allowed.

At a node, try all shapes and assign their nonsingleton roles to distinct explicit agents. All remaining agents, known or anonymous, receive $C$. Reject explicit failures of EFX and the strict residual bounds. For each candidate, first remove from the possible anonymous set all rows that fail EFX at $C$. Only a triple can cause this. To test a Pareto improvement, try every shape again and assign each new nonsingleton role to an explicit agent or an anonymous row. Explicit participants must weakly gain. An explicit agent not picked gets $C$, so all explicit agents needing strictly more than $C$ must be picked. Anonymous participants initially hold $C$. Each anonymous role can be filled independently, since multiplicities are unrestricted. At least one role or one unpicked explicit agent must strictly improve.

If an improvement has no anonymous participant, reject the candidate. Otherwise remove from the possible anonymous set the rows that could fill one chosen anonymous role. When only an anonymous participant improves strictly, designate one such role and include only rows giving that strict improvement if that role is chosen. Repeat the improvement test until no improvement is possible, or abandon the candidate. Removing rows cannot create a new possible improvement. The resulting candidate covers arbitrary multiplicities of every remaining row.

Thus the only populations left to check must contain at least one of the removed rows. Choose a candidate minimizing the number removed and branch on the first removed row present, making one copy explicit and excluding earlier removed rows from the pool. Rows that were never removed are still allowed. If no rows are removed this branch is finished. This procedure only needs to terminate in the concrete two runs. Assertions flag any uncovered node or depth limit. Both runs close by five explicit agents.

Run in this directory with assertions enabled.

~~~sh
g++ -std=c++20 -O3 -march=native five-residual.cpp -o /tmp/five-residual
/tmp/five-residual 3
/tmp/five-residual 4
~~~

| Residual stocks | Row orders | Three explicit | Four explicit | Five explicit | Uncovered |
|---|---:|---:|---:|---:|---:|
| 3, 2 | 233 | 942,065 | 191,620 | 13,040 | 0 |
| 4, 1 | 121 | 110,410 | 18,299 | 2,540 | 0 |

## Four residual goods

Now $W=\{r\}$. Agent $r$ reaches every other agent by an arrow path, using the same maximal-path argument as in the two-extra proof. Agents other than $r$ form the set $O$.

### Residual goods of two types

The $n-1$ outside goods must all be copies of the remaining type $C$. Every agent strictly prefers $C$ to both residual types. This holds for $r$ because some strict arrow to the outside must leave $r$ and the matched item of $r$ is at least as valuable as every residual good to $r$.

If someone strictly prefers a residual pair to $C$, give them that pair. Give each of two others a $C$ and one of the two remaining residual goods. Everyone else receives a $C$. The counting lemma with the entire stock as $L$ applies.

Otherwise every residual pair is valued at most as highly as $C$. If someone strictly prefers a residual triple to $C$, give them that triple and give someone else $C$ with the remaining good. Everyone else receives $C$. In any weak improvement all agents cover $C$ and two strictly exceed it. There are no residual singletons. Three pairs are harmless. A quadruple would have to contain all four residual goods, so at most one agent could exceed $C$. With a triple and a pair, if the triple contains $C$, the pair must consist of residual goods and the two strict gains over $C$ are impossible. Otherwise all deletions are covered. This proves EFX in every weak improvement.

Finally if no residual triple beats $C$ for anyone, every residual pair is strictly worse than $C$ by positivity. Assign the four residual goods together to any agent valuing them at least as highly as $C$ if one exists, and assign everyone else $C$. In any weak improvement the absence of residual singletons persists. No pure residual pair is possible with every agent covering $C$. Only the quadruple or a residual triple with the other residual good paired with $C$ remains possible, and all deletions are covered. If nobody values the four goods together at least as highly as $C$, choose an arbitrary recipient. No other agent can give up their $C$ in a weak improvement. Keeping every $C$ in place leaves the recipient in need of all four residual goods, proving efficiency directly. The initial allocation is EFX by the triple bound.

### Four copies of one type

Call that type $A$, normalizing it to value one for each agent separately. Other types are $B,C$. Each agent in $O$ has an original matched good worth strictly more than one.

**Some agent $t\in O$ has matched value below two.** Use the smaller graph induced by $O$. Let $d$ be the maximum number of strict arrows on a path ending at $t$, and $S$ the set of starts of such paths. Every arrow into $S$ in this smaller graph is a tie from within $S$. Since $r$ reaches $S$, the first entry must be an arrow from $r$. Choose $i_0\in S$ maximizing the value of its matched item to $r$, and take a simple path from $i_0$ to $t$ with $d$ strict arrows.

Give $t$ two copies of $A$, shift the path forward, and give $r$ the old good of $i_0$ plus an $A$. There remains one $A$. If $|S|\ge2$, add this good to any slot holding an original item of $S$ other than the one given to $r$. The counting lemma applies with $L$ consisting of all four $A$'s and the original items of $S$. Indeed everyone weakly covers $L$, and all $|O\setminus S|$ agents outside $S\cup\{r\}$ strictly cover $L$. Three additional agents strictly cover it. These are $r$, the recipient of the last $A$, and the tail of the first strict path arrow or $t$ if $d=0$. The tail belongs to $S$ by maximality of the strict count on its suffix, and it receives an item from outside $S$. If $d=0$, then $t\in S$ and its new pair is strictly better than its original item. In either case these three additional agents are distinct.

If $S=\{i_0\}$, let its item be $X$. No other outside agent holds another copy of $X$, since such a copy would give a tie arrow into $S$. All $n-2$ other outside items must be of the other type $Y$. Their holders strictly prefer $Y$ to $X$ and to $A$. If $i_0$ or $r$ does too, apply the five-residual result with four $A$, one $X$, and $n-2$ copies of $Y$. That result required only that at most one agent fail to rank $Y$ strictly above both other types.

Otherwise both $i_0$ and $r$ value $X$ at least as highly as $Y$. For $r$ this follows since $r$ reaches $i_0$ directly and the arrow must be strict. A tie from $r$ to the only member of $S$ would preclude any path with a strict arrow ending there. In particular $r$ values $X$ above one. There is no strict path from $i_0$ to any other outside agent because the first step to $Y$ could at most be a tie and all subsequent $Y$-to-$Y$ arrows are ties. If $t$ were different from $i_0$ we would have $d=0$ and $t\in S$, impossible. Thus $i_0=t$ and its pair of $A$'s beats both outside types. Form three pairs $2A$, $X+A$, $Y+A$ held respectively by $t,r$ and one original $Y$ holder. These three agents strictly cover all single goods, and the rest have their top item $Y$. The counting lemma applies.

**All agents in $O$ have matched value at least two.** Replace two copies of $A$ by one token $D$ of value two, leaving the other two copies unchanged. Match the $n$ goods other than $A$ so that every agent receives value at least two. This is feasible by giving $D$ to $r$ and retaining all other original matches. Choose a matching maximizing welfare subject to this lower bound. Construct the arrow graph anew, calling the new source set $W'$. No cycle can contain a strict arrow by the optimal choice. The two unused goods are strictly worse than every match. Hence the proof for two extra goods applies starting at this matching, since those are the only properties of its initial matching that proof uses.

If $|W'|\ge2$, use the counting-lemma branch of the two-extra proof. Every weak improvement in the token instance then consists of two pairs within the low set and other singleton goods, and both pair holders strictly exceed every individual item of the low set. The latter follows since the required strict agents exhaust all outside goods and all pair slots.

If $W'$ is just the holder of $D$, all other agents have value strictly greater than two. In the two-extra construction the holder of $D$ strictly improves too, either by receiving $D$ with the two remaining $A$'s or by receiving another item they value at least as highly as $D$ together with one $A$. Hence every agent in every weak improvement there has value strictly greater than two.

In both branches expand $D$. Every weak improvement in the original problem has no $A$ singleton. At most three bundles are nonsingletons, so some bundle holds two of the four $A$'s. Collapse two together back into $D$, obtaining a weak improvement in the token instance. The two-extra proof guarantees it is EFX. If $D$ is a singleton, its expansion gives a pair with deletion value one. If its slot contains any $A$, removing one of these has exactly the same effect as deleting one of the two $A$'s inside $D$. The only remaining possibility is a pair $D+X$ with $X$ an outside type, since a triple using $D$ must also contain the two unpaired $A$'s. But $D+X$ would force the other pair to be $2A$. In the first branch both pair holders would have to strictly exceed the value of $D$, and in the second branch everyone strictly exceeds two. Both contradict the pair $2A$. Thus every original weak improvement is EFX.

Finally if $W'$ is a singleton holding an ordinary item $X$ other than $D$, all other ordinary items must be a different type $Y$, and their holders strictly prefer $Y$ to $X$ and $A$. The sole member of $W'$ must have a strict outgoing arrow. Take a path with the maximum number of strict arrows in the whole graph. This number is positive since the source set does not include every agent. The tail of its first strict arrow belongs to $W'$ by maximality. This arrow cannot go to $D$, since its source has value at least two. Thus it goes to an item $Y$. At most one agent, the holder of $D$, can fail to prefer $Y$ strictly to both $X$ and $A$. Apply the five-residual result again.

This exhausts the cases for $n+3$ goods of at most three types. Together with the two-extra proof it covers all smaller supplies as well.
