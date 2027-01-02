# The sharp bound with a public item ranking

**Theorem.** For $n-1$ known agents and a last agent with a known ordering of the individual goods, one can partition any $m\le n+3$ goods into $n$ slots before seeing the last agent's other preferences. For every choice of preferences consistent with that ordering, the slots can be assigned to give EFX, including deletions of goods of zero value. All agents may have arbitrary monotone valuations. The ordering may refine ties.

In fact the partition comes with either a fixed assignment or **two** assignments differing in the slot given to the last agent. A single comparison by that agent suffices to select the assignment. When $n\ge3$ the bound is sharp, even among strictly positive additive valuations, by [the two-profile construction](two-choices.md). That note also gives the sharp bound $n+2$ when the assignment must be fixed.

For five agents the threshold with a public ranking is therefore eight goods. The statement concerns the information needed to choose a partition and leaves ordinary EFX for arbitrary numbers of goods open.

## Proof

The case $n=1$ is immediate. Through $n+2$ goods, use the [reserved-slot construction](reserve-boundary.md). With a triple and all other slots singletons give the triple to the last agent. With only singles and pairs give a slot containing a highest-ranked good among the pairs. With no pairs, give any slot. These choices use just the ranking.

Suppose $m=n+3$. Below, “highest” refers to the last agent's given order. A **covered** good or set is one worth at most the observer's own bundle. A set is **desired** if some known agent strictly prefers it to their own bundle. Unqualified comparisons of this kind concern the known agents. We can ignore comparisons by the last agent against singleton slots because their deletions leave only the empty set.

For a partial assignment to the known agents, draw an edge from each to the owner of any strictly preferred bundle. In an acyclic such graph each vertex can be reached from a root, a vertex with no incoming edge. Every observer covers the bundle at any root. To shift a path beginning at a root and ending at an agent desiring a new bundle, give every earlier vertex its successor's original bundle, and give the endpoint the new bundle. This frees the original root bundle and strictly improves everyone on the path. Length zero is allowed.

### Obtaining five goods and an initial pair

Give each known agent in sequence a favorite remaining singleton. They all cover every singleton among the four leftovers $F$. Every strict envy edge goes toward an earlier picker, so the singleton graph is acyclic.

If no pair from $F$ is desired, first test the triples from $F$. If none is desired, put all of $F$ into the last agent's slot. Otherwise choose a desired triple, and a root with singleton $x$ reaching an agent desiring it. Make slots from the triple and the pair consisting of $x$ and the remaining good of $F$. Keep the other singletons. The last agent may have either of these two nonsingleton slots. To give them the triple, keep the old assignment with $x$ enlarged. To give them the pair, shift the path and give its endpoint the triple. All known agents in either assignment cover every deletion, by the old coverage of $x$, the leftover singletons and all leftover pairs. The last agent chooses a favorite of the two, which suffices by monotonicity.

Otherwise choose a desired pair from $F$ and a root with singleton $x$ reaching an agent desiring that pair. Let
$$
T=F\cup\{x\},\qquad h=\text{highest good in }T.
$$
We claim there is an assignment to the known agents using every good outside $T$ as a singleton and using one pair $P\subseteq T\setminus\{h\}$, in which every known agent covers every singleton in $T$. When $x=h$, shift the path to the desired pair. When $x\ne h$, simply enlarge the original $x$ by a member of $F$ other than $h$. In both cases the old coverage proves the claim.

### Maximizing over the initial pairs

Keep this $T$ fixed. Among all assignments as in the claim maximize the sum of known agents' own utilities. Denote the maximizing assignment by $X$, its pair by $P$, and the owner of that pair by $k$. The strict envy graph is acyclic since a cycle rotation would improve the sum and preserve all requirements. Write $R=T\setminus P$, a triple containing $h$.

If no pair in $R$ is desired, give $R$ to the last agent. Their bundle contains $h$ and hence covers both deletions from $P$. The known agents cover all deletions by construction.

Suppose a pair in $R$ is desired. We record three facts, stopping if a fixed assignment is found.

1. Every singleton root $y$ ranks higher than $h$. Otherwise give the last agent $h$ together with one other good of $R$, and enlarge $y$ with the remaining good of $R$. Every known agent covers $y$ and every singleton in $T$. The last agent has the highest good among the three pairs, so also covers all deletions.
2. No singleton root $y$ reaches an agent desiring a pair $Q\subset R$. Otherwise shift that path, giving $Q$ to the endpoint, and reserve $y$ together with the remaining good of $R$ for the last agent. Again all known agents cover every deletion and the last agent has the highest good among the pairs.
3. No agent reachable from $k$ desires any pair $P'\subseteq T\setminus\{h\}$. Otherwise shift a path from $k$ to that agent and give the endpoint $P'$. This frees $P$, so overlap between $P$ and $P'$ is allowed. The new assignment still has every singleton outside $T$, one pair avoiding $h$, and all the original singleton coverage. The strict improvement contradicts maximality. This argument works whether or not $k$ is a root.

By reachability from roots and facts 2 and 3, some agent $j$ reachable from $k$ desires a pair of the form $Q=\{h,z\}$ in $R$. Fix that path. Write $w$ for the third member of $R$, and set $B=P\cup\{w\}$.

### Two disjoint paths or two possible assignments

Suppose an agent $i$ desires a pair $P'\subset B$. By fact 3, $i$ is unreachable from $k$, so a singleton root $y$ reaches $i$. The path from $y$ to $i$ and the fixed path from $k$ to $j$ are disjoint, since an intersection would allow $k$ to reach $i$. Shift both paths, giving $P'$ to $i$ and $Q$ to $j$. This frees $P$ and $y$. Give the last agent $y$ together with the one good of $B\setminus P'$. All known agents cover all deletions and, by fact 1, the last agent has the highest good among the pairs.

Finally suppose nobody desires any pair in $B$. Use $B,Q$ and all the original singletons outside $T$. The known agents already cover every deletion in these slots in $X$. To reserve $Q$, use $X$ with the pair $P$ enlarged to $B$. To reserve $B$, shift the fixed path from $k$ to $j$, giving $Q$ to $j$. Neither assignment reduces any known agent's utility. Thus the last agent can choose the preferred of $B,Q$, completing the proof. $\square$

The maximization involves only six possible initial pairs. For each, allow an edge from an agent to a slot if its value covers every singleton in $T$. A maximum-weight perfect matching on these edges finds the best assignment for that pair. Thus the construction uses polynomially many operations and value queries.

## Implementation check

Run `python3 -IS efx/general/ordinal-boundary.py` from the research directory. The script constructs the partition and all promised assignments for 4,000 deterministic test profiles with two to five agents, including monotone nonadditive rows. All seven branches occur. It checks every known agent's deletion comparisons directly and verifies the ranking or two-slot guarantee for the last agent. These tests use exhaustive assignment search in place of weighted matching.

## Extending the same partition guarantee through lower tiers

**Theorem.** Suppose the first $n-1$ agents are known, with nonnegative additive utilities. Suppose a head of at most $n+3$ goods is followed by arbitrarily many ordered blocks, each containing one or two goods. Every known agent values each good from an earlier block at least as highly as each good in every later block, counting the head as the first block. The only information needed from the last agent to choose a partition is their item ranking **within the head**. Every monotone valuation consistent with this ranking admits an EFX assignment of that partition, with no ranking assumption on the remaining goods for this agent.

There is a more general extension principle. For any partial partition, call a slot *reservable* if the known agents can be matched to the other slots while covering all one-good deletions, including those from the reserved slot. Suppose at least one slot is reservable. One can add the lower blocks so that all formerly reservable slots stay reservable and every enlarged slot is reservable.

**Proof.** Write $d_i$ for the maximum deletion value to agent $i$ and call a slot acceptable to $i$ if its value is at least $d_i$. Choose a maximum-total-utility acceptable matching of all known agents, leaving slot $x$ free. No known agent strictly prefers $x$ to their match. We first show that whenever we enlarge $x$ in such a way that all matched agents cover all deletions of the enlarged slot, no reservable slot is lost.

Indeed the matching survives, so $x$ remains reservable. For any set $S$ of known agents, if some member accepts the enlarged slot, then $S$ has its own matched slots and that extra neighbor. Otherwise no member loses any acceptable slot. Their new thresholds are determined by deletions elsewhere, because the whole enlarged slot lies below those thresholds. Thus after withholding any previously reservable slot each set $S$ still has at least $|S|$ neighbors. Apply Hall's theorem.

A one-good block can be added to $x$ directly, since every deletion is worth at most the unenvied old slot. For a pair $g,h$, if neither $x+g$ nor $x+h$ is strictly preferred by any agent to their match, add both to $x$. Every deletion is covered. Otherwise choose a desired enlargement, say $x+g$, and add $g$ there. Some agent can switch to $x+g$ to improve the matching strictly. A new maximum-total-utility acceptable matching must therefore use this slot. If it did not, its unchanged slots would have been acceptable before adding $g$, since thresholds cannot decrease. This contradicts the old maximum. Hence the new unmatched slot $y$ differs from $x$, so all its goods belong to earlier blocks. Give it $h$ by the one-good rule. Iterating proves the extension principle.

Now initialize with the head partition from the first theorem. For each possible valuation of the last agent, some originally reservable slot covered every head deletion for that agent. Its value has not fallen. All new deletions in enlarged slots are covered by those slots themselves. It therefore suffices for the last agent to take a favorite among the final reservable slots. There are at most $n$ such choices, and the known agents can be matched to the remaining slots by definition. $\square$

More generally, any initial partition admitting a common set of possible last-agent valuations can use the same extension. The proof only needs each of these valuations to have at least one reservable slot covering all initial deletions. This recovers the [full reservation argument](README.md) when every initial slot is reservable.
