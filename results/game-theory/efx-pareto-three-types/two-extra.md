# EFX and Pareto optimality with at most two extra goods

**Theorem.** For $n$ agents and at most $n+2$ goods, strictly positive additive valuations admit a complete EFX and Pareto optimal allocation. Neither the number of types nor the pattern of ties is restricted.

Here a weak improvement allows equality for every agent. We construct an allocation all of whose weak improvements are EFX, including that allocation itself. Maximizing welfare over these weak improvements gives the conclusion. With at most $n$ goods a welfare-maximizing injection works since every original holder needs a nonempty bundle. Write the number of goods as $n+k$, where $k=1$ or $2$.

## Counting lemma

Suppose a set $L$ of goods has the following two properties for a complete allocation with positive own utilities.

* Every agent values their bundle at least as much as every single good in $L$.
* At least $|M\setminus L|+k$ agents strictly prefer their bundles to **every** single good in $L$.

The same conditions hold in any weak improvement. Every agent must still hold a good. Each strict agent must receive an outside good or a bundle of size at least two. There are only $|M\setminus L|$ outside goods and at most $k$ nonsingleton bundles. Therefore every outside good must be a singleton, and the nonsingletons must be exactly $k$ pairs drawn from $L$. This proves EFX.

## An initial matching

Choose a maximum-total-value assignment of one distinct item $g_i$ to each agent $i$, leaving $k$ goods unused. Put $u_i=v_i(g_i)$. Draw an arrow $i\to j$ for $i\ne j$ if $v_i(g_j)\ge u_i$, marking the arrow strict if the inequality is strict. No directed cycle contains a strict arrow, by rotating the items. Likewise, every agent weakly prefers their item to every unused item, and if an agent ties an unused item, no path ending at that agent contains a strict arrow. Indeed the path could shift forward, ending with that unused item. A walk can be made simple by deleting cycles without changing its number of strict arrows.

Let $W$ be the set of agents at which **no** path containing a strict arrow ends. This set is nonempty since a path with the largest possible number of strict arrows must begin there. No arrow into $W$ is strict or comes from outside $W$, by prepending paths. In particular every agent weakly prefers their item to all items of $W$ and to the unused items, strictly so for every outside agent.

If $|W|\ge k$, give the unused items to $k$ different members of $W$, one apiece. The counting lemma applies with $L$ the items of $W$ together with the unused goods. This settles $k=1$ and leaves only $k=2$, $W=\{r\}$. All agents other than $r$ strictly prefer their own item to every item of the three-element set $R$ consisting of $g_r$ and the two unused goods. Also $r$ can reach every other agent by a directed path. A path maximizing the number of strict arrows among paths ending at a given agent must start in $W$.

## Moving a pair from the three remaining goods

Work in the graph on the agents other than $r$. Call an agent $t$ a candidate if some pair $P\subset R$ has $v_t(P)\ge u_t$. For any such $t$ let $d_t$ be the maximum number of strict arrows on a path ending at $t$ in this smaller graph. A path of length zero is allowed.

First suppose some candidate has $d_t>0$ or can take a pair with $v_t(P)>u_t$. Fix such a candidate and choose a best pair $P$ for that candidate. Let $S$ consist of all starts of paths to $t$ having $d_t$ strict arrows. As before, every arrow into $S$ is a tie from within $S$. Also $r$ has an arrow to some member of $S$. Indeed take any path from $r$ to $S$ and consider its first entry. Choose $i_0\in S$ maximizing $v_r(g_{i_0})$ on $S$, so $v_r(g_{i_0})\ge u_r$.

Take a simple path $i_0,\ldots,i_l=t$ with $d_t$ strict arrows. Give $r$ the item $g_{i_0}$ and the remaining good of $R\setminus P$. Shift the path forward, giving $g_{i_{j+1}}$ to $i_j$ for $j<l$, and give $P$ to $t$. All other agents keep their items.

Apply the counting lemma with $L=R\cup\{g_i:i\in S\}$. Everyone weakly covers all its individual items, and every agent outside $S\cup\{r\}$ strictly covers them. This accounts for $|M\setminus L|$ strict agents. We have two more. Agent $r$ strictly covers them by the maximal choice of $i_0$ and positivity. If $d_t>0$, the tail of the first strict arrow belongs to $S$ since its suffix still has $d_t$ strict arrows. That agent strictly gains. If $d_t=0$, then $t\in S$ and the chosen pair gives $t$ a strict gain. This proves the claim in this case.

## The remaining ties

All candidates now have $d_t=0$ and all their best pairs tie their original utility. Let $S$ consist of all agents reaching any candidate in the smaller graph, including each candidate itself. Again every arrow into $S$ is a tie from within $S$. Put $O=N\setminus(S\cup\{r\})$. Agents in $O$ strictly prefer their own items to every pair of $R$ and to each item of $S$.

One option is to let $r$ take all of $R$, leaving the original items to everyone else. If $S$ is nonempty there is another option. Choose $i_0$ maximizing $v_r(g_{i_0})$ over $S$ and use a path from $i_0$ to a candidate, giving the latter a best pair and shifting as above. Every agent other than $r$ receives utility exactly $u_i$ in either option. Choose whichever option gives $r$ more utility, breaking ties arbitrarily. Thus $r$ strictly covers every pair of $R$ by the first option and every item of $S$ by the second when present.

In any weak improvement no good of $R$ can be a singleton. Indeed every agent strictly covers all three individual items. With two extra goods this leaves just two possible shapes.

* A triple equal to $R$ and all other bundles singletons. Everyone covers all its pairs since there are no strict candidates.
* Two pairs, one equal to a pair of $R$ and the other containing the third item of $R$ and some $g_j$ outside $R$. Every agent in $O$ and also $r$ requires an item indexed by $O$ or the second pair. They cannot take the first pair or a singleton indexed by $S$. Since there are $|O|+1$ such agents, the second pair cannot use up an item indexed by $O$. Therefore $j\in S$. Everyone covers every item in both pairs, proving EFX.

This includes $S=\varnothing$, when the second shape is impossible. The proof is complete.
