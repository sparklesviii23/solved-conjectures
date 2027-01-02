# EFX and Pareto optimality with two exceptional items

**Theorem.** For any number of agents with strictly positive additive valuations and any supply $(m,1,1)$, a complete EFX and Pareto optimal allocation exists. Values are arbitrary real numbers. This special case of the three-type question allows an unlimited number of agents and copies of the repeated type.

Call the repeated items coins, and the two exceptional items $B,C$. Normalize each agent's coin value to one and write $b_i,c_i$ for the other two values. An optimum of total normalized welfare is Pareto optimal. With one agent the result is immediate. With at most as many items as agents, maximize welfare among injective assignments. EFX holds and a Pareto improvement would have to preserve all the nonempty bundles and hence be another injection. Take $n\ge2$ and $m\ge n-1$. Put
$$
L=\lfloor m/(n-1)\rfloor,\qquad r=m-(n-1)L\le n-2.
$$
In comparisons with a pure bundle of $a$ coins it suffices to attain at least $a-1$.

## 1. Both item maxima are at least one

If distinct agents attain the two maxima, give them the respective items, and distribute the coins one at a time to an agent of least current normalized utility. An agent who got a coin finishes at most one above the final minimum, by considering their last coin. Each observer values each remaining item at most as much as its holder, who values each item at least one. Thus removing any item from a bundle with coins suffices. Bundles without coins are singletons or empty. The allocation maximizes welfare.

Otherwise one agent $i$ maximizes both. Write $P=\max_{k\ne i} b_k$ and $Q=\max_{k\ne i} c_k$. If $\max(P,Q)\le L$, give both items to $i$ and use the same coin rule. The only new comparison is when $i$ gets no coins. All others then get at least $L$ coins, enough after deleting either item. Again welfare is maximum.

Suppose $\max(P,Q)>L$. Interchange the names of the items if necessary so that
$$b_i+Q\ge c_i+P.$$
Give $B$ to $i$ and $C$ to an agent $j\ne i$ attaining $Q$. This maximizes welfare among all split assignments, including those giving neither item to $i$. Consolidation at anyone other than $i$ has welfare at most $m+P+Q\le m+b_i+Q$. For consolidation at $i$, agent $j$ needs at least $Q$ additional coins, and no agent besides $i$ can give any up. Thus Pareto optimality follows if the number $a_i$ of coins assigned to $i$ is strictly less than $Q$.

* If $P,Q\ge1$, use initial scores $P,Q$ at $i,j$ and zero elsewhere. Give each coin to a current minimum score, incrementing that score by one. For each observer other than $i$, the value of any slot is bounded by its score and the value of that observer's own slot equals its score. For $i$, add $b_i-P$ to every score for these comparisons, using $c_i-Q\le b_i-P$. A deletion lowers the score of a slot by at least one, and any slot receiving a coin finishes at most one above the least score. This proves EFX. If $a_i\ge Q$, all other scores are at least $P+a_i-1$. When $Q>L$ this forces $i$ and all $n-2$ pure agents to hold at least $L+1$ coins each, impossible. When $P>L$, all pure agents hold at least $L+1$, and $j$ has at least $P+a_i-1-Q>L-1$ coins. Together with $a_i\ge1$ this is again impossible.
* If $P<1$, then $Q>L$. Give $j$ no coins, $i$ exactly $L$, and all pure agents $L$ or $L+1$, giving $r$ of them the extra coin. All agents have utility at least $L$, and after any deletion the other agents see at most $L$ in any slot. Here $a_i=L<Q$.
* If $Q<1$, then $P>L$. Give $i$ no coins, $j$ exactly $L$, and give $r$ of the pure agents $L+1$ and the others $L$. The same comparisons apply except for $i$ looking at $j$. That agent values the largest remainder at $L+\max(0,c_i-1)\le b_i$ since $b_i\ge P>L$ and $b_i-c_i\ge P-Q>L-1$. Again $a_i<Q$.

## 2. At least one item maximum is below one

Relabel so that $c_k<1$ for every $k$. Set $b=\max b_k$, $t=\lfloor b\rfloor$, $K=\lfloor(m+t)/n\rfloor$. For a bundle define its integer load as its coin count plus $t$ if it contains $B$. The total load is fixed at $m+t$. For any agent, the value of any bundle containing at most one exceptional item is strictly below its load plus one, and with both items it is strictly below its load plus two.

Choose $i$ attaining $b$. We use the following split-assignment rule. Begin with $B$ at $i$, $C$ at another agent $j$, and some specified loads. The same rule will work after a swap, so denote the current respective holders by $u,v$. Require $b_u>t$ if $b>t$, and $b_u=t$ otherwise.

**Trade lemma.** Any Pareto improvement of a split assignment satisfying this requirement must preserve every load and either keep the item holders or swap $B$ and $C$ between them. A strictly improving swap leaves the new $B$ holder with $b_v>t$.

Indeed every current utility is at least the load. In a split reallocation no load can decrease. Thus every load is fixed. Agent $v$ must retain some exceptional item since $c_v>0$. If $b>t$ the same holds for $u$, proving the split claim. If $b=t$, only $C$ offers a strictly positive premium, so it must remain with $v$ and no strict improvement is possible.

For consolidation the only load that might decrease is that of the joint recipient, by at most one. If $b=t$ even that is impossible, since $b_k+c_k<t+1$ for everyone. The sole positive premium from $C$ then cannot be improved without hurting its old owner. If $b>t$ and a third agent gets both, both old holders would require increased loads. If one old holder gets both, that agent would have to lose one load unit to the other. The extra item contributes a premium strictly below one, so this is impossible too. Finally, a swap needs $b_v-t\ge c_v>0$. This proves the lemma.

Consequently take a Pareto-improving swap at fixed loads if one exists and is feasible, else keep the assignment. The new allocation is Pareto optimal because an improving reverse swap would contradict the first improvement. In the following constructions we check EFX for either feasible permutation allowed by the lemma.

* If $K<t$, equivalently $m<(n-1)t$, give $i$ the singleton $B$, give $j$ exactly $L$ coins and $C$, and balance the others at $L$ or $L+1$ as before. Here $L<t$, so a swap at fixed loads is infeasible. All utilities are at least $L$ and all deletion remainders for other agents are at most $L$.
* If $K\ge t$, distribute the loads at $K$ or $K+1$. If at least two slots have load $K$, let $i,j$ have two such slots, and use the split rule. Every own utility is at least $K$. In the $C$ slot deleting any item leaves value at most $K$. In the $B$ slot deleting a coin leaves strictly less than $K$ since every $b_k<t+1$, and deleting $B$ leaves $K-t$. Pure slots are immediate. These comparisons persist after an improving swap.
* The remaining case has just one load $K$. Give that slot both items and all other agents $K+1$ coins. Choose a holder $h$ as follows. If $\max_k(b_k+c_k)\ge t+1$ choose a maximizer of the sum. Otherwise choose $h=i$. The holder has value at least $K$, and every other agent sees any one-deletion remainder there at most $K+1$, using $b_k<t+1,c_k<1$. This gives EFX.

For the last case, the sum-maximizing choice is efficient by welfare. In the other choice, if $b=t$ and some other sum is larger, transferring both items would still require an integer payment at least $t+1$ since $b_i+c_i>t$. This payment is impossible because all sums are below $t+1$. The same reasoning applies for $b>t$. In a split reallocation only the new $B$ holder could give up coins since $C$ alone is worth less than one. If $i$ loses both items they require at least $t+1$ coins, impossible. If $i$ keeps $B$ there is no payer for $C$. If $i$ keeps $C$, another agent taking $B$ can compensate $i$ only by paying exactly $b$ when it is integral and they tie at the maximum. This gives no strict improvement. The proof is complete.
