# A singleton and a band of values at the cutoff

Consider $n$ agents, $k$ copies of $A$ with $1\le k<n$, $m$ copies of $B$ and a singleton $C$. Normalize each strictly positive additive valuation to
$$
v_i(A)=b_i,\qquad v_i(B)=1,\qquad v_i(C)=c_i.
$$
Assume $c_i\le1$ for every agent. Let $a\ge1$ be an integer. Assume at least $k$ agents have $b_i>a$, and at most $k$ have $b_i\ge a+1$.

**Theorem.** A complete EFX and Pareto optimal allocation exists under either of the following additional conditions.

1. $m+ka<2na$.
2. Every $b_i<a+1$.

In the second case the stock of $B$ is unrestricted. In particular this covers $k$ agents valuing $A$ in the same open unit interval above one, with everyone else valuing it below the upper end of that interval. The singleton may be worth more than $A$ to some agents.

Put $p=a+1$. Charge price $p$ for each $A$ and one for $B,C$. Let
$$
T=\left\lfloor\frac{m+ka}{n}\right\rfloor,\qquad s=m+ka-nT.
$$
Call the $k$ agents of highest $b_i$ the selected agents, breaking ties as necessary. They have $b_i>a$. A nonselected agent has $b_i<p$ unless there are more than $k$ agents with $b_i\ge p$, excluded by hypothesis.

## Few copies of the repeated good

If $T<a$, put $d=n-k$. For $m<d$ there are at most $n$ goods. A welfare maximizing injection is EFX and Pareto optimal by positivity. Otherwise write $m=dq+r$, $0\le r<d$. We have $1\le q<a$. Give the selected agents one $A$ each and the others $q$ copies of $B$ each, distributing the remaining $r$ copies and $C$ singly among the latter agents. Everyone has utility at least $q$, and $k+r+1$ agents strictly exceed it. Apply the [threshold criterion](general/contested.md) with $A$ protected, thresholds $q$ and ordinary bundle size parameter $q+1$. Indeed any $q$ ordinary goods have value at most $q$. This gives the conclusion.

## Prices and two useful bounds

Now $T\ge a$. We use an allocation with one $A$ per selected agent and none elsewhere. The total price is $nT+s+k+1$. If $s<n-k$, give the selected agents price $T+1$, give $s+1$ other agents price $T+1$ and the rest price $T$. Put $C$ in a nonselected slot of price $T+1$, filling all remaining prices with $B$. Each agent gets utility at least $T$.

In any weak Pareto improvement everyone must keep at least their price. For a nonselected agent this follows from $b_i<p$, $c_i\le1$ and own value strictly above own price minus one. For a selected agent, one $A$ at a lower price cannot give enough utility, and without $A$ they get at most $T$. Two or more copies at a lower price are impossible in case 1 since $T<2a$, and in case 2 they only decrease utility relative to price. Thus every price is preserved.

All one-item remainders now cost at most $T$. Nonselected agents cover them. Selected agents with $b_i\le p$ cover them too. For a selected observer with $b_i>p$ we are in case 1, so at most one $A$ is in any remainder and the observer already had value $T+1-p+b_i$. This covers the remainders as well. Hence any weak improvement is EFX. As usual choose one maximizing welfare among them to obtain Pareto optimality.

## When more slots need an additional good

Suppose $s\ge n-k$. Write $K=T+1$ and $l=s+k+1-n$, so $1\le l\le k$. Use prices $K+1$ for $l$ selected agents and $K$ elsewhere. Fill the prices with $B$ after placing each selected agent's $A$ and the singleton $C$. The singleton will be placed either in a nonselected slot, or in one of the $l$ high-price slots. These placements are feasible since $K\ge p$.

For each observer put
$$
d_i=p-b_i,\qquad e_i=1-c_i.
$$
Thus the utility of a bundle of price $P$ with $x$ copies of $A$ and $y$ of $C$ is $P-d_i x-e_i y$. We have $d_i<1$ on selected agents, $d_i>0$ on nonselected agents and $0\le e_i<1$ everywhere.

Every selected agent gets at least $K-d_i$. After a deletion from a high-price slot the remainder has value at most $K-d_i$ if it contains $A$, and at most $K+1-p\le K-1$ otherwise. Remainders from low-price slots have price at most $K-1$ and at most one $A$. Thus all selected agents' comparisons hold. Nonselected agents at utility $K$ also cover every deletion. A nonselected singleton recipient at $K-e_i$ covers them whenever $e_i\le d_i$. These observations prove EFX for the initial assignments below.

### Case 1. The supply is bounded

Suppose $T<2a$. Put $C$ on any selected high-price slot, with holder $h$. In a weak improvement every agent other than $h$ must retain at least their price. The argument above applies since even $K+1\le2a+1<2p$. Agent $h$ can release at most one unit of price, and only by giving up both $A$ and $C$. Indeed their utility exceeds $K-1$, and losing a price unit while retaining either exceptional item cannot be compensated by saving a discount strictly below one.

If no unit is released, nobody can hold two copies of $A$ and no nonselected agent can accept even one while retaining utility $K$. Each selected agent keeps one. If a unit is released, some nonselected agent must gain a price unit and take an $A$, unless one selected agent now takes two. In the latter case the gaining agent had price $K+1$ and now pays $2p$, so both their items are $A$. No nonselected agent acquires $A$ in this case. All selected agents other than $h$ retain at least one $A$, since only one unit was released and nonselected acquisitions require a gain.

Consequently any slot costing $K+1$ has one $A$, and the only possible still dearer slot is $2A$. Deleting one of these two leaves a singleton $A$, covered by all selected observers since $K\ge p$, and by the others since $b_i<p$. At lower prices the same deletion bounds as before apply. Every weak improvement is EFX, proving the result.

### Case 2. There is no agent at or above the price of A

Here $d_i>0$ everywhere. First suppose some $e_j<d_j$. We may take such a $j$ outside the selected set, choosing a new set of $k$ with $d_i<1$ if necessary. Indeed if there are exactly $k$ eligible agents then every noneligible agent satisfies $e_j<d_j$. Put $C$ at $j$. Everyone has utility strictly above their price minus one, so prices are fixed under improvement. A pure $B$ holder at full price can accept no $A$. The singleton recipient cannot take one either, since $d_j>e_j$. No selected agent can take two $A$ at fixed price, so each keeps one. Moving $C$ from $j$ is possible only to an observer with $e_i=0$. If this would strictly improve $j$, the initial allocation need not be Pareto optimal, but all high-price slots still have one $A$, and all the deletion bounds persist. This proves the claim in this subcase.

If $e_i\ge d_i$ for everyone with equality somewhere, put $C$ at such a tie outside the selected set. This is possible since then every agent has $d_i<1$. Prices are again fixed. The tie holder can take one $A$ in exchange for $C$ but cannot take two. No selected agent can take two either. A selected agent replacing $A$ with $C$ must be indifferent. A strict improvement is impossible.

Finally let $e_i>d_i$ for all $i$. Make an agent $h$ minimizing $d_i+e_i$ the holder of a high-price slot containing $A$ and $C$. All agents have $0<d_i<1$, so we may select any $k$ that include $h$.

Every other agent must keep at least their price. At fixed prices nobody else can take $C$, since $e_i>d_i$ and other agents bear at most one $A$ discount. Thus $h$ keeps $C$, cannot take two copies of $A$ as well, and each other selected agent must keep their $A$. No strict gain is possible.

As in case 1 the only remaining possibility is that $h$ releases one price unit and gives up both exceptional items. One other agent $j$ gains that unit. The fixed-price agents cannot take $C$ or more copies of $A$ than before. Thus $j$ must take $C$ and at least one additional $A$. Weak improvement requires
$$
1\le d_h+e_h\le d_j+e_j\le1.
$$
All inequalities are equalities. Agent $j$ can take only one additional $A$, all other counts are then forced, and no gain is strict. This proves the theorem.

## Several copies per agent

The price argument also allows the number of copies of $A$ to exceed the population. In the following separate theorem take any $k,m$ and use the same normalized values $b_i,c_i$ with $c_i\le1$. Choose any integer $p\ge2$ and set
$$
K=\lfloor(kp+m+1)/n\rfloor,\quad l=kp+m+1-nK,\quad q=\lfloor K/p\rfloor.
$$
Assume $K\ge p$. Make two groups $H=\{i:b_i\ge p\}$ and $L=\{i:b_i<p\}$. Assume $c_i<1$ for $i\in H$. Choose an integer $w$ between zero and $\min(l,|H|)$, with $w=0$ unless $p$ divides $K+1$. Set
$$
r=k-q|H|-w.
$$

**Theorem.** A complete EFX and Pareto optimal allocation exists if
$$
0\le r<|L|,\qquad r\le |\{i\in L:b_i>p-1\}|.
$$

For example, take $n=6$, $p=3$, two agents with $b_i\ge3$ and $c_i<1$, three with $2<b_i<3$, and one with $0<b_i<3$. For every $q\ge1$ the result applies to $k=2q+3$, $m=12q-8$, since $K=3q$, $l=2$, $w=0$. Both repeated supplies can grow without bound in a fixed population with arbitrarily large ratios between individual values.

**Proof.** Give $q$ copies of $A$ to each agent of $H$, except that $w$ of them get $q+1$ and price $K+1$. Give the other $r$ copies singly to selected members of $L$ with $0<d_i=p-b_i<1$. There are $l-w$ high-price slots remaining, costing $K+1$ each. The rest cost $K$. Write $e_i=1-c_i$. As before use $B$ to fill all assigned prices.

Every member of $H$ with at least $q$ copies of $A$, price at least $K$ and no $C$ attains at least
$$
K+q(b_i-p).
$$
This bounds the value of every possible bundle of price at most $K$ to that agent. Furthermore they cannot lose price in a weak improvement. This follows by the same bound at price $K-1$ for those of price $K$, and by the strict excess of at least one over the displayed bound for those of price $K+1$.

If $l-w>r$, give the remaining high prices first to all $r$ selected agents and one nonselected member of $L$, who gets $C$. Assign any outstanding high prices arbitrarily among the remaining agents. Every member of $L$ attains at least $K$ and strictly exceeds their price minus one. Thus every price is fixed under improvement. Any remainder has price at most $K$, proving EFX throughout.

If $l-w=0$, put $C$ with a nonselected agent in $L$ at price $K$. Again every price is fixed. Remainders from price-$K$ slots cost at most $K-1$. The only other slots, if any, belong to the $w$ agents whose price $K+1$ is exactly $(q+1)p$. They must keep all $q+1$ copies of $A$ if $b_i>p$. Even if $b_i=p$, they can release none. Indeed nobody in $H$ can take any additional $A$ at fixed prices. No selected agent can take two and the singleton recipient might take several but only by giving up $C$. To avoid that issue in this case, choose the nonselected singleton recipient as follows. If any $e_i\le d_i$ in $L$, choose one with strict inequality if possible, otherwise a tie. As in case 2 above this is compatible with selecting $r$ other eligible agents. The recipient then cannot take two, and can take one only at a tie, when nobody else in $L$ can accept $C$ for a strict gain. If no such agent exists, nobody else can take $C$ instead of their single $A$. At fixed prices nobody in $H$ can take $C$, since each is already at the maximum possible value at their price and $c_i<1$. Thus there is no capacity to absorb a released $A$. Every deletion from the $w$ slots costs at most $K+1-p\le K-1$, as needed.

Finally let $1\le l-w\le r$. Give all these remaining high prices to selected agents. Use the three choices of singleton recipient in case 2 above within $L$, with $r$ in place of $k$. The deletion argument there applies to all slots in $L$. The $w$ exceptional slots in $H$ cost only $K+1-p$ after deletion and the other slots in $H$ cost at most $K-1$ after deletion. The following details ensure that the efficiency argument persists.

* At fixed prices every agent in $H$ is at capacity for $A$ and already maximizes value, so cannot absorb $C$ or more $A$. The fixed-price arguments of case 2 show that $L$ cannot absorb any additional $A$ either. Thus all $A$ counts in $H$ are unchanged and the same conclusions about efficiency and deletions follow.
* A price release can occur only in the last subcase, with $e_i>d_i$ throughout $L$. The releasing holder gives up both $A$ and $C$. Only one agent gains a price unit, and must take $C$ as well as an extra $A$, because nobody at a fixed price can take either extra item. This is impossible in $H$. An agent at capacity with price $P$ needs price at least $P+1$ for the next $A$ alone. The gaining agent thus belongs to $L$, and the equality chain from case 2 applies unchanged.

This proves the second theorem. $\square$

## Finite audit

Run `python3 -IS efx/band.py`. The checker implements the constructions for $T\ge a$ in the first theorem and all branches in the second. It tests 11,019 constructions, enumerating 14,945 weak improvements including each original allocation. It checks every deletion on the original allocations and on every strict Pareto improvement. The distinction matters. In the tie subcase there can be other assignments with exactly the same utility vector that violate EFX, even though no strict Pareto improvement exists.

For example, take rows $(22,4,2),(14,4,2),(13,4,1)$, stocks $(2,10,1)$ and $p=4$ after normalization. The construction $(A+2B,A+3B,5B+C)$ gives utilities $(30,26,21)$, as does $(A+2B,6B+C,A+2B)$. In the second assignment the last agent sees $6B$ after deleting $C$, worth $24>21$.
