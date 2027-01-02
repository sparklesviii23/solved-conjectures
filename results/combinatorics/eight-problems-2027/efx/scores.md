# EFX and Pareto optimality under agreement on strict scores

The next sufficient condition for question 1 allows any numbers of goods, types and agents. Write $p$ for a common positive additive score on goods. Say that a valuation refines $p$ if $p(X)<p(Y)$ implies $v(X)<v(Y)$ for all bundles. Ties in $p$ are completely unrestricted. A local version below needs comparisons only at selected levels.

**Theorem.** If the agents' valuations refine $p$, there is a complete EFX and Pareto optimal allocation.

Choose among all complete partitions a lexicographically greatest nondecreasing list $b_1,\ldots,b_n$ of bundle scores. Assign its slots to the agents in any order. Every partition realizing this same list satisfies
$$p(X_j-g)\le b_1\quad\text{for every }g\in X_j.$$
Indeed if this failed, moving $g$ to a minimum slot would raise both affected scores strictly above the former minimum. The number of minimum scores would fall without introducing any smaller score, contradicting maximality.

Now process the slots in order of increasing score, breaking ties arbitrarily. At stage $i$, let the corresponding agent choose a favorite bundle $X_i$ among those extending the previous choices to a complete partition realizing all prescribed scores on their respective slots. This set is nonempty by induction. The tie rule is specified below.

For EFX, every deletion has score at most that of the observer. The only possible difficulty occurs at equality, say $p(X_j-g)=b_i$. Then $b_j>b_i$, so slot $j$ is later. At the turn of $i$ there was a feasible alternative giving $X_j-g$ to $i$ and $X_i+g$ to $j$, preserving all scores. Hence $i$ weakly prefers $X_i$ to this deletion. This proves EFX.

To ensure Pareto optimality when utilities have ties, **break ties by the best possible utilities for the later agents in their order**. Equivalently, maximize the vector of utilities lexicographically over complete assignments of the prescribed scores. This still gives the favorite property used above. Any Pareto improvement must preserve all scores since a decrease hurts its recipient and their sum is fixed. It would improve the lexicographic vector, a contradiction.

## Local version and concrete families

It suffices to assign each agent $i$ to a slot of score $b_i$ for which
$$
\min_{p(X)=b_i} v_i(X)>\max_{p(Y)<b_i} v_i(Y).
$$
Use $-\infty$ for an empty right side. This is the only strict comparison used in the proof. Thus, for a proposed $p$, finding suitable agents for the slots is a bipartite matching problem. Even the minimum on the left can be restricted to bundles extendible to the chosen score list. Neither comparisons between other levels nor a uniform order on the individual goods are needed.

For example, suppose all scores are positive integers and $b_n=B>0$. Let the agents rescale independently so that $(1-\epsilon_i)p(g)\le v_i(g)\le(1+\epsilon_i)p(g)$ for each good, with $0\le\epsilon_i<1/(2B-1)$. Then the test holds since
$$
(1-\epsilon_i)b_i>(1+\epsilon_i)(b_i-1)
$$
whenever $b_i>0$. A fixed positive perturbation radius suffices as the number of agents and goods grows, provided the ratio of total score to agents and the largest item score remain bounded. Indeed $B\le p(M)/n+\max_g p(g)$ by the deletion property for the whole stock $M$.

With unit scores put $m=qn+r$, $0\le r<n$. There are $n-r$ slots of size $q$ and $r$ of size $q+1$. For a slot of size $k\ge1$ it suffices that the sum of an agent's $k$ smallest item values exceeds the sum of their $k-1$ largest. This permits $n-r$ completely arbitrary strictly positive agents when $q=1$. The remaining $r$ need only value their two least valuable goods together above their most valuable good. This conclusion includes Pareto optimality.
