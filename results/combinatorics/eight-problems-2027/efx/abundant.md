# EFX and fractional Pareto optimality when all supplies grow

**Theorem.** Fix any strictly positive real additive valuation matrix on finitely many agents and types. There exists $K$ such that if every type has at least $K$ copies, there is a complete EFX allocation that is Pareto optimal even against fractional reallocations. The stocks can grow at unrelated rates.

In fact, one additional good of a separate fixed type may be present. In particular for the three-type question this covers $(a,b,1)$ for all sufficiently large $a,b$ with fixed valuations. No genericity or rationality is assumed. The proof gives existence of a profile-dependent threshold, without a numerical bound.

The distinction from EFX alone is important. For context on abundant goods, see [Peng](https://hexagonmath.org/pdf/2612.00534v1), including the analysis of sequences of inventories in Section 4. We need an allocation on which positive welfare weights support every assigned good. We first construct such weights which work along an entire subsequence and then separate the comparisons that could obstruct rounding.

## A fixed set of prices

Suppose there were counterexamples with every ordinary stock tending to infinity. Pass to a subsequence so that the additional good is either always present or always absent. In the fractional problem with each inventory $m$ choose a maximizer of the sum of logarithms of utilities. It exists with positive utilities $u_i^m$ since the equal split is feasible, the feasible set is compact and a zero utility sends the objective to minus infinity.

Every type $g$ assigned positively to $i$ maximizes $v_i(g)/u_i^m$ over agents. Otherwise transferring a small fraction would increase the objective by the directional derivative. Thus at prices $p_g^m=\max_i v_i(g)/u_i^m$ the assigned bundles all cost one, and each agent is envy-free. These prices and utility weights may be rescaled by a common factor. Scale to make the largest price one.

Write $\beta_i^m$ for the rescaled weights on utilities. With $v_{\min},v_{\max}$ the extreme positive entries, we have
$$
v_{\min}/v_{\max}^2\le\beta_i^m\le1/v_{\min}.
$$
Indeed some weight is at least $1/v_{\max}$, so every rescaled price is at least $v_{\min}/v_{\max}$. Each agent holds goods positively, giving the lower bound. The upper bound follows directly from the maximum price.

Pass to a subsequence so that the weights converge and the set of positive assignment entries is constant. Write
$$
w_i=\lim_m\beta_i^m v_i,\qquad p_g=\max_i w_i(g),\qquad T_i=\{g:w_i(g)=p_g\}.
$$
These are now fixed. Each $w_i$ is a **positive** multiple of the corresponding valuation. Each original positive entry uses a type in $T_i$.

Pass to a further subsequence so that each fractional entry is bounded or tends to infinity. Every agent has a divergent entry by envy-freeness and positivity, and every ordinary type has one by the stock assumption. Set all bounded entries to zero and move their contents, for each ordinary type, to one of its divergent entries. Omit the optional additional good until the end. Write $X_i^m$ for the resulting ordinary bundles and $S_i$ for their supports. Each $S_i$ is nonempty and contained in $T_i$. Define
$$
E_{ij}^m=w_i(X_i^m)-w_i(X_j^m).
$$
All $E_{ij}^m$ are bounded below since before the moves there was exact envy-freeness and we moved bounded amounts. Moreover
$$
S_j\not\subseteq T_i\quad\Longrightarrow\quad E_{ij}^m\longrightarrow+\infty . \tag{1}
$$
Before the moves the gap measured with $\beta_i^m v_i$ was a sum over $j$'s goods of the nonnegative slacks $p_g^m-\beta_i^m v_i(g)$ times quantities, by equal spending. A divergent entry with strictly positive limiting slack forces divergence. Changing to $w_i$ multiplies the comparison by a factor tending to one. The bounded moves preserve divergence.

## Making the remaining comparisons symmetric

Consider all subsequences and all ordinary fractional allocations on them at the fixed weights satisfying the properties just established. Namely, they clear the ordinary markets, have constant nonempty supports $S_i\subseteq T_i$ with every positive entry divergent, the gaps are bounded below and (1) holds. Pass to subsequences so every gap is either bounded or tends to positive infinity. Maximize the number of divergent ordered gaps and then the number of positive entries. Such a choice exists because both numbers are integers in fixed finite ranges and we exhibited a starting sequence.

Draw an arc $i\to j$ for every bounded gap between distinct agents. On each arc $S_j\subseteq T_i$. We claim that no arc joins distinct strongly connected components.

Suppose there is such an arc. For each arc take the vector $e_i-e_j$ in agent space. Let $d$ be the vector of least Euclidean norm in the convex hull of these vectors for **intercomponent** arcs after orthogonal projection onto the subspace constant on each component. It is nonzero. A vector constant on components and strictly decreasing along the acyclic component graph has positive inner product with all these projected vectors. By the first variation toward each such vector,
$$
d_i-d_j\ge\|d\|^2>0\quad\text{on intercomponent arcs}.
$$
We can express $d$ as a nonnegative linear combination of the original arc vectors. Indeed use the convex coefficients before projection. The correction has sum zero on every component. Within a strongly connected component every difference $e_a-e_b$ is a sum of arc vectors along a directed path, so every zero-sum correction is available.

Choose $R_m\to\infty$ so slowly that it is little-oh of every divergent entry and every divergent gap, for example the square root of the least of these quantities. For each coefficient $f_{ij}$ transfer goods of price $R_m f_{ij}$ from $j$ to $i$, using any fixed type in $S_j$. This fractionally transfers an amount $R_m f_{ij}/p_g$ of that type. All transfers are feasible simultaneously for large $m$, and all transferred goods are maximizers for the new owners. Old positive entries and old divergent gaps remain divergent. Each new nonzero entry is divergent as well.

Agent $i$'s own price changes by $R_m d_i$. On every old arc $i\to j$, the old value $w_i(X_j^m)$ was exactly its price. Its new value is at most the new price. Thus the gap increases by at least $R_m(d_i-d_j)$, nonnegative on every arc and divergent on intercomponent arcs. If any new support at $j$ lies outside $T_i$, the new price minus $w_i$ on that bundle diverges too, proving (1) for the new sequence. This contradicts maximality of the divergent gap count.

Every remaining arc therefore lies on a directed cycle. If $g\in S_j\setminus S_i$ on such an arc, make the same transfers with coefficient one on that cycle and zero elsewhere, using $g$ on this arc. Net price changes are zero. The same argument preserves all divergent gaps and (1), and the number of positive entries increases, a contradiction. Hence supports are nested on each arc and identical throughout each component. Within a component, prices of all bundles differ by bounded amounts, because the two-way gaps are differences of prices and are bounded below. Between components every ordered comparison has a divergent positive gap.

## Rounding and the additional item

For each ordinary type round the positive entries to floors and distribute the remaining units among those entries, at most one each. The stock is integral and all changes are bounded. Pool the resulting items within each component. Every member values every item of that pool at its price in the $w_i$ units. If the optional additional item exists, choose any agent attaining its price and put it in that agent's component pool.

Within each component sort all items by nonincreasing price, breaking ties by type, and place each in a currently least expensive bundle. For the common price this is EFX. Removing the last good added to any bundle restores a previous minimum, and every other deletion leaves at most that much. If the additional good is present, give the bundle containing it to the chosen agent by permuting the final bundles. All agents attain their own prices and value every other bundle at most at its price. Thus internal EFX and the welfare support survive.

For clarity, this procedure preserves divergent cross-component gaps. At all times the spread of bundle prices in the greedy procedure is at most the highest item price $P$. During the consecutive block of type $g$, the price spread before and after the block is at most $P$. Hence the number of copies of $g$ given to any two members differs by at most $2P/p_g$. Each bundle therefore differs by only a bounded amount in each coordinate from the old component average, including the bounded rounding changes and optional item. For an observer $i$, their old own value differs only boundedly from the value of their own component average. The average of the old bundles of another component was worse by a divergent amount. Thus all cross-component comparisons are envy-free for large $m$.

Finally each item goes to a maximizer of the positively rescaled values $w_i(g)$. Hence the allocation maximizes a strictly positively weighted sum of utilities even over fractional allocations. This proves fractional Pareto optimality, contradicting the counterexample sequence. $\square$

