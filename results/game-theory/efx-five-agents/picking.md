# EFX by comparing positions in a picking sequence

All valuations are additive and nonnegative. This gives sufficient conditions for arbitrary numbers of agents and goods. No agreement on rankings is required.

## The picking rule

Write $m=nq+r$, $0\le r<n$, and suppose $m\ge n$ (otherwise use singletons). Choose an order of the agents. Call the first $n-r$ agents short and the other $r$ long. Make $q$ rounds in that order. Then let just the long agents have one more round in their relative order. Every pick is a favorite remaining good. Write $q_i$ for agent $i$'s number of picks and $x_{i,t}$ for their $t$th pick.

**Lemma.** An earlier agent never strongly envies a later one. For a later agent $i$ comparing to an earlier one $j$ with $q_j\ge2$, it suffices that
$$
v_i(x_{j,1})\le \sum_{t=q_j-1}^{q_i}v_i(x_{i,t}).
$$

**Proof.** Earlier agent $i$'s $t$th pick precedes both $j$'s $t$th and $(t+1)$st picks whenever they exist. After any deletion, match the remaining picks of $j$ in order to the initial picks of $i$. There are at most $q_i$ of them. Each matched pick was still available at the corresponding turn of $i$.

Now let $i$ be later. Its $t$th pick precedes $j$'s $(t+1)$st pick. If $j$'s first pick is deleted, all remaining picks are covered this way. Otherwise match the $q_j-2$ remaining picks other than the first, in order, to the first $q_j-2$ picks of $i$. These picks cover their matches. The inequality pays for the first pick using the remaining picks of $i$. $\square$

## A test before any goods are assigned

Let $w_{i,1}\le\cdots\le w_{i,m}$ list observer $i$'s item values in increasing order and $M_i=w_{i,m}$. At global pick number $u$ (starting at one), the picking agent $i$ gets value at least $w_{i,m-u+1}$ since that many goods remain.

For each position $p$ in the order define a bound $B_i(p)$ by the following rule. If no earlier position gets two or more picks, put $B_i(p)=+\infty$. Otherwise let $a$ be the largest number of picks received by an earlier position. Let $u_t(p)$ be the global pick number for the $t$th turn at this position, namely
$$
u_t(p)=(t-1)n+p\quad(1\le t\le q),\qquad
u_{q+1}(p)=qn+p-(n-r)\quad(p>n-r).
$$
Here $u_t(p)$ denotes the same pick number in both formulas. With $q(p)$ the number of picks at that position, put
$$
B_i(p)=\sum_{t=a-1}^{q(p)} w_{i,m-u_t(p)+1}.
$$
If the agent-position graph with edges $M_i\le B_i(p)$ has a perfect matching, its order produces an EFX allocation. This follows immediately from the lemma. For instance, when $n\mid m$ and $q\ge2$, position one has no constraint and each subsequent position requires only
$$
M_i\le w_{i,n-p+1}+w_{i,2n-p+1}.
$$
For five agents the last position here can have four arbitrarily small items provided its largest value is at most the sum of its smallest and sixth-smallest values. Earlier positions permit weaker conditions.

Some simpler consequences are useful without a matching calculation.

* If one agent is arbitrary and each other agent values their best item at most as highly as their two least valuable distinct items together, put the arbitrary agent first. When $r>0$ the first long agent may instead use the sum of the three smallest values, since all earlier agents take fewer goods.
* Instead of using $M_i$ in the test, one may try a specific order and use the largest value to $i$ of any earlier first pick whose owner receives at least two picks. Thus a few exceptionally valuable goods need not satisfy the range bound. For five agents there are only 120 orders.
* The lemma itself is sharper still. The last two or three actual picks of the observer may be better than the lower bounds from their positions. All these conditions include deletions of goods of zero value.

## An unrestricted remainder after a favorable initial assignment

Let $X_i$ be a starting allocation and $R$ any nonempty remaining set of goods. For observer $i$ let $M_i=\max_{x\in R}v_i(x)$, and for each different agent $j$ set
$$
d_{ij}=\min_{x\in X_j\cup R} v_i(x),\qquad
s_{ij}=v_i(X_i)-v_i(X_j).
$$
Suppose $s_{ij}\ge-d_{ij}$ for all pairs. Draw an arrow $i\to j$ if $s_{ij}< M_i-d_{ij}$. If this graph is acyclic, use any topological order for the agents, making ordinary cyclic greedy picks from $R$ (including the first few agents in a partial final round).

For an observer earlier than the target, its own picks cover the target's picks by matching turns. For a later observer, its own picks cover all except possibly the first target pick, which is worth at most $M_i$. The ordering condition gives $s_{ij}\ge M_i-d_{ij}$ in the latter case. Thus any deletion, always worth at least $d_{ij}$ when available, suffices.

One example has one private good per agent, worth at least every remaining item to its intended owner, but worth at most every remaining item to every other observer. Give these goods to their owners. Then $s_{ij}\ge M_i-d_{ij}$ for every pair. No restriction is needed on the rankings or ratios among the remaining goods. The same test applies to bundles instead of private singletons.

## Removing dominant singletons

The preceding conditions can also be applied after setting aside $k<n$ agents with one designated good each. For any reserved observer let the value of their assigned item cover the sum of their largest $\lceil(m-k)/(n-k)\rceil-1$ values among the remaining goods, treating negative counts as zero. If the picking rule on the remainder succeeds, the reserved observers cover all its deletions by cardinality, and the remaining agents cover every deletion from a reserved singleton. This conclusion uses the balanced sizes of the picking rule without initial assignments.
