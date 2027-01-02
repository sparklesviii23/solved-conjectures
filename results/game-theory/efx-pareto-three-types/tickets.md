# Personalized bivalued goods with multiplicities in binary

**Proposed theorem.** Each agent has strictly positive additive valuations taking at most two values on individual goods. The two values and the set of preferred goods can be different for every agent. With rational input there is an algorithm polynomial in the number of agents, the number of columns, the bit lengths of the values and the logarithm of one plus the total stock, returning a complete EFX and Pareto optimal allocation in count form.

[Davidiuk and Ignatiev](https://arxiv.org/abs/2612.48002) proved existence and polynomial time for explicitly listed goods. They asked about binary multiplicities in Section 8. This note addresses that algorithmic question. The algorithm applies to three types whenever each agent assigns at most two distinct values. It uses their principle of controlling the number of low items received by agents whose high values were lowered. The search uses ordered matchings with a separate procedure for jumps.

## An allocation certificate

Write $m$ for the number of items, assumed positive, and normalize the lower value to one. Write $b_i>1$ for agent $i$'s higher value. A constant agent has an empty favorite set and an arbitrary unused higher value.

Give each item a price at least one, and let $p_i$ be the lowest price of an item favored by $i$, or infinity if none. We use a nonnegative level $t$. Agent $i$ receives $h_i$ favored items of price $p_i\le b_i$ and $x_i$ other items worth and priced at one, called fillers. When $h_i=0$ there is no restriction $p_i\le b_i$. We require

* each bundle price is at least $t$, and after any single deletion is at most $t$,
* if $b_i>p_i$ then $h_i\ge\lfloor t/p_i\rfloor$ and $x_i<p_i$.

These requirements suffice. If $b_i\le p_i$, all values to $i$ are at most prices and the agent attains the price of their own bundle. Otherwise, each remainder contains at most $\lfloor t/p_i\rfloor$ favorites of $i$, so its premium over price is at most $h_i(b_i-p_i)$, attained by $i$ at home. This proves EFX.

For Pareto optimality, a weak improvement requires weakly greater price and a strict improvement requires strictly greater price. This follows by the same premium comparison if the number of favorites does not increase, or if $b_i\le p_i$. Otherwise just the new favorites cost at least $(h_i+1)p_i>h_i p_i+x_i$. Summing prices precludes a Pareto improvement.

## Ordered matchings

At a given $t$ each agent has $m+1$ tickets for favored goods. The bids in order are
$$
a_{i,1}=b_i,\qquad
a_{i,h}=\min(b_i,t/(h-1))\quad (2\le h\le m+1).
$$
A ticket can be matched to any of the agent's favorites. There are also $m$ dummy tickets of bid one, each matching any good. Process the tickets in decreasing order of bid. Accept a ticket exactly if it and all previously accepted tickets can be matched simultaneously. At the end take any such matching. All goods are covered because of the dummies. We always order equal bids of a given agent by increasing ticket number, so each agent's real tickets accepted are a prefix. A good assigned to a dummy is available as a filler.

We use the same rule in smaller markets of selected agents and goods, with dummies matching the whole smaller market. Here are the needed properties.

**Matching facts.** The sets of matchable tickets form a matroid. Indeed for two matchable sets of different sizes, superpose their matchings. Some alternating path has an edge of the larger matching at both ends, so augmenting the smaller matching adds one of the larger set's tickets. Thus greedy takes a maximum possible number from every initial segment. Swapping adjacent tickets in the order either preserves the accepted set or exchanges just these tickets. The decision at each position depends only on whether the rank of the processed prefix increases. In particular advancing a single ticket across an entire block either has no effect or replaces one crossed ticket with the advancing ticket. Indeed it can enter the selected set at most once as it moves left, by the matroid closure property.

If we retain a subset of agents and a subset of goods such that every retained accepted ticket is matched to a retained good and conversely, the corresponding selected set is still greedy for the restricted order. Keep the matched dummies for the retained goods and discard the others, adding unused dummies at the end of the dummy block if needed. A rejected real ticket that became feasible along with the earlier retained selected tickets would have been feasible globally by keeping the earlier removed tickets on their original goods. The same argument applies to rejected dummies. After restoring enough dummies, they still fill exactly the remaining goods at the end of their block, since real bids below one are not used in that order. Selected tickets remain feasible by restriction.

**Pricing fact.** Suppose a market has permitted price bounds $1\le L\le U\le\infty$ such that

1. all goods can be filled by tickets bidding at least $L$,
2. all tickets bidding strictly above $U$ are simultaneously matchable.

Then prices in $[L,U]$ can be chosen so that a matched ticket gets a cheapest eligible good at a price no higher than its bid and every unmatched ticket bids at most the price of each eligible good.

Indeed every matched bid is at least $L$ and every unmatched bid at most $U$ by greedy. From each unmatched ticket, traverse its eligible goods, then the matched ticket at each reached good, then its eligible goods, and so on. Every reached good is matched to a ticket appearing earlier than the starting ticket. Otherwise a simple alternating path ending at a good with a later matched ticket would allow the starting ticket to be added to the earlier selected ones. Set each good's price to the maximum of $L$ and the bids of all unmatched tickets reaching it. The price is at most the matched bid. Every good eligible for the matched ticket is reached whenever this good is, so it is a cheapest eligible good. This proves the fact. Any dummy good costs one.

In a local market use $p_i$ for the least local favorite price. We maintain that it is also a least global favorite price. On a greedy assignment, the matched and first unmatched ticket bounds show
$$
(h_i-1)p_i\le t\quad (h_i>0),
\qquad h_i p_i\ge t\quad (b_i>p_i).
$$
The second assertion uses the next ticket, which exists even when $h_i=m$. In the strict case zero matches are impossible. Choose
$$
x_i=\max(0,\lceil t-h_i b_i\rceil).
$$
When $b_i>p_i$ this is zero. When $h_i>0$ and $b_i=p_i$ this is the least number of fillers bringing the price up to $t$. When $h_i=0$ it is just $\lceil t\rceil$. Thus the price and favorite-count conditions hold. In particular with any positive number of fillers the pre-deletion price is at most $t+1$.

At an exact integer crossing of $t-h_i b_i\ge0$ one may also take one more filler, since the price after deleting it is $t$. This never applies to a strict agent with $b_i>p_i$ in a greedy state, since $h_i>0$ and $t\le h_i p_i<h_i b_i$.

## Sweeping the level

Start with the entire market and bounds $[1,\infty]$. At intermediate stages let
$$
F=\sum_i(h_i+x_i)
$$
count the actual favorite items plus the requested fillers. We stop when $F=m$. Then every good not used as a favorite can be placed in any filler position. Indeed such goods cost one and no agent with a filler position has a price-one favorite, since $b_i>1$ and the strict condition would force $x_i<1$.

At $t=0$ we have $F\le m$. We describe an increasing sweep of $t$. On intervals without changes of order keep the greedy selection fixed. Whenever a ceiling increases, add the new filler positions one at a time at the equality level, stopping immediately at $m$. Handle changes of order at an event before any such additions for the interval on its right.

Here is the exact tie convention on open intervals. Among equal rising bids order by decreasing $b_i$, breaking remaining ties by agent index. Among equal constant real bids order by increasing ticket number, then agent index. The only possible change at a level $t_0>0$ is a crossing at
$$
t_0=q p,\qquad q\in\{1,\ldots,m\},
$$
where $p$ is a cap $b_j$ or the dummy price one. At this bid the following blocks meet.

* Flat bids already at $p$ have ticket numbers at most $q$, or are dummies.
* Rising bids with ticket number $q+1$ and cap strictly greater than $p$ overtake the flat block.
* Bids of number $q+1$ with cap exactly $p$ come last on both sides. They were behind the continuing rising bids by the cap tie rule, and they stay behind the earlier flat bids by the ticket-number tie rule.

Thus only the second block moves. Advance each of its tickets in order across the first block at the exact equality level. Treat simultaneous crossings in different markets or at different bid values separately. There is no order issue at zero, using the order immediately to its right.

Consider one advance changing the selected tickets. The gaining agent $i$ goes from $q$ to $q+1$ matches. Their filler count is zero on both sides since $b_i>p$. If the displaced ticket is a dummy, $F$ increases by one. Otherwise its agent $j$ has cap $p$ and goes from $h\le q$ matches to $h-1$. The increase of $F$ is exactly
$$
\Delta=\lceil(q-h+1)p\rceil-\lceil(q-h)p\rceil\in[1,\lceil p\rceil].
$$
In particular $F$ never decreases. Moreover **before the advance** $p_i=p$ at any prices from the pricing fact. The entering ticket is unmatched and bids $p$, giving $p_i\ge p$. Superpose a matching before and after the exchange. There is an alternating path from the entering ticket to the displaced ticket in the old matching. Along that path prices of goods are nondecreasing by the cheapest-eligible-good property. The last good costs at most the displaced bid $p$, proving equality.

## Filling a skipped integer

If an advance would take $F$ from below $m$ to above $m$, do **not** make the advance. At this moment the deficit
$$
R=m-F
$$
satisfies $1\le R<\Delta$ and hence $R<p$. In particular $p>1$. Take the matching and prices just before the advance in this market.

Freeze every good priced exactly $p$ in this market, together with all its agents of minimum favorite price $p$. Keep their real matches fixed. No such good is a dummy good. The gaining agent $i$ is among these agents. For a frozen agent $j$ keep $h_j$ fixed and use
$$
x_j=\max(0,\lceil t-h_j p\rceil).
$$
This agrees with the previous rule at $t_0$. Their fixed number of matches is at most $q+1$. If $b_j>p$ it is at least $q$. Throughout $t_0\le t\le t_0+R$ their price and deletion conditions hold, and a strict agent still has at least $\lfloor t/p\rfloor=q$ favorites and at most $R<p$ fillers. At exact ceiling crossings use the single-insertion convention, staying within the interval. The gaining agent has exactly $q$ matches and thus requests $R$ more fillers by the end of this interval. If we reach its end, the deficit has certainly been filled.

Split the remaining market at price $p$. Goods below $p$ and agents of minimum favorite price below $p$ form the lower market, with bounds $[L,p]$. Goods and agents above it form the upper market, with bounds $[p,U]$. An agent with no favorites stays on the upper side. These are restrictions of the current matching, hence of the current greedy choice. Continue the order changes still due at this level in the restricted markets, then sweep as before. There is no ambiguity in restricting the dummy block, since the current split is above price one, and that block is needed only in the lowest market.

Here are the invariants justifying this procedure.

* The lower market still permits filling all goods with bids at least $L$ by its present matching, and the upper market likewise with bids at least $p$. Bids can only increase.
* All upper-market bids exceeding $U$ up to the new stopping level remain simultaneously matchable. This was required in the parent market, and every upper agent has **no** eligible goods in the newly lower or frozen parts because their prices at the split were strictly less than that agent's minimum. Dummies do not exceed $U$.
* Any lower-market ticket bidding above $p$ before level $(q+1)p$ had bid at least $p$ at the split. Indeed a rising ticket beyond number $q+1$ cannot reach that bid earlier. All such tickets were matched at the split because each lower agent had a cheaper eligible good, so they remain simultaneously matchable in the lower market.
* The separated prices preserve global minima. An agent in a lower part may like higher goods but never needs them because some local favorite costs at most the boundary. An agent in a frozen or higher part had no cheaper favorite across the split. The same reasoning applies at every subsequent split, including price ties.

The first market meets both pricing requirements for all $t$. The new stopping level $t_0+R$ is strictly less than $(q+1)p$. It is also no later than any previous stopping level. In fact if an earlier split was made at $s$ with deficit $R'$, its gaining agent has already added $\lceil t_0-s\rceil$ fillers at the new split, and all other changes in $F$ apart from this frozen group were nonnegative in total. Therefore $R\le R'-\lceil t_0-s\rceil$.

The process terminates. Each split freezes at least one new agent permanently. Without splits the initial sweep must reach or exceed $m$ by $t=m(1+\max_i b_i)$ since even one agent's filler count is then at least $m$. After a split we have the stated stopping level. All changes except advances can be taken one unit at a time. This proves existence with the desired certificate.

## Binary multiplicities

Assume the numerical data are rational. Let $n$ be the number of agents and $k$ the number of input columns, with each column's multiplicity in binary. All operations below use integer counts and rational numbers of polynomial bit length.

**Greedy by prefix ranks.** In any current market, the rank of an initial segment of the order is a maximum flow. Give each agent a source capacity equal to the number of their tickets in the segment. Connect them to favorite columns, and give the columns sink capacities equal to stocks. Include a dummy agent connected to every column. Edge capacities $m$ suffice. Integral flow gives the rank and can recover a matching by counts. For any test ticket, the number of tickets from each other agent preceding it is obtained by binary search in that agent's ordered list, comparing bids and applying the tie convention. This works also after any chosen number of advances at the current crossing, because the order in each agent's list is unchanged. The dummy list is handled by the same count rule.

Whether a ticket is selected is given by the two ranks immediately before and through it. Since selected tickets for each real agent form a prefix, binary search gives all $h_i$ in polynomial time. A flow with the selected counts gives a matching in count form. No list is expanded.

**Compressed pricing.** For the price construction all copies of a column have the same neighbors, hence the same price. For each agent only the largest unmatched bid is needed as a starting bid, and alternating reachability can be computed on agent and column vertices, going from a column to every agent with a positive matched count of it. This gives exactly the traversal on individual copies since reaching one copy from a ticket reaches every copy of that column. Within an agent, the outgoing eligibility list is the same at every matched ticket. Include dummies in this rule. Consequently each split keeps whole columns together.

**Locating events.** Let $D$ be the product of denominators of the $b_i$ after normalization. Every order crossing has level $q b_j$ or $q$, and every filler crossing with fixed counts has level $h_i b_i+z$, $z$ an integer, or an analogous level with a frozen price. Every frozen price is some $b_j$. Thus all events and stopping levels lie on the grid of step $1/D$. The bit length of $D$ is at most the sum of input denominator bit lengths after normalization.

At each sweep stage, consider **nominal** totals without any further freezing. At a grid point use the order immediately to its right and the right limits of the filler ceilings. A midpoint to the next grid point gives the same data. At the final stopping level use instead the left order and the actual ceilings there, before further changes. This last total is already large enough by the gaining agent argument or the initial upper bound. These totals are nondecreasing. Compute them directly by the rank procedure and binary search for the first grid point reaching $m$. At the starting point of a resumed sweep the remaining changes at that very point must be included in the search.

Replay just that event, using the left order with the exact ceilings, or the saved intermediate orders if the event is at the starting point. At each bid value at most one rising ticket per agent advances. Thus there are only polynomially many advances to examine even if each crosses exponentially many flat tickets. An exact tie order after each advance is determined by the two blocks and the number already advanced. A chosen order of processing different bid values and markets can be saved on a split by simply restricting these orders. The right limiting order for the next open interval is always the canonical one. If the count is met during the filler changes, carry out exactly the required number of additions. If an advance would overshoot, compute prices, split and resume as above.

The grid need never be stored. Its index range up to the initial upper bound has bit length $O(\log(m+1)+\log D+\log(1+\max_i b_i))$. There are at most $n$ splits. The rank, matching, pricing and event computations therefore have polynomial total bit complexity. Assign any leftover dummy goods to filler positions by counts. The resulting allocation and prices have polynomial size. $\square$

## Beyond two values per row

The certificate gives a sufficient condition for three types with genuinely three-valued rows. More generally, suppose there are **special** columns and ordinary items. Normalize each ordinary item to one for every agent. Agent $i$ marks some special columns as favorites, valuing each at $b_i>1$. Fix $P\ge1$. Unmarked special columns can have arbitrary values in $(0,P]$ to this agent, varying by column. Put
$$
T=\lceil m/n\rceil-1,\qquad z=\lfloor T/P\rfloor.
$$
For each nonempty subset $S$ of the special columns, write $N(S)$ for the agents marking some column in $S$ with $b_i\ge P$. Assume
$$
z |N(S)| > \text{total number of items in }S . \tag{2}
$$
Then a complete EFX and Pareto optimal allocation exists.

First replace all unmarked special values by one and run the algorithm. Its level is at least $T$, since some bundle has at least $\lceil m/n\rceil$ items. Let $S$ consist of all special columns priced strictly below $P$. If nonempty, every member of $N(S)$ has $p_i<P\le b_i$ and receives at least $z$ favorites, all of columns in $S$. This contradicts (2). Thus every unmarked value is at most its item's price on restoring the actual values.

We also need all special items to have been assigned to a marking agent. For $P>1$ this follows from their prices being greater than one. For $P=1$, apply the same counting argument to $S$ consisting of columns of price exactly one, since $b_i>1$ for every marking agent and $\lfloor t/p_i\rfloor\ge z$ there. Thus all fillers are ordinary. Every owner still attains the claimed bundle value, and the premium comparisons in the allocation certificate are unchanged as upper bounds for arbitrary alternatives. This proves the claim.

For example, take four agents with rows $(6,3/2,1),(3/2,5,1),(4,4,1),(1/2,3/2,1)$, marking the entries greater than two. Let stocks be $(2s,2s,16s+4)$ for any positive integer $s$. For $P=2$ we have $T=5s$, $z=\lfloor5s/2\rfloor$, and the two singleton neighborhoods have size two while the union has size three. Thus (2) holds. This permits overlap of the two favorite sets and variation in the unmarked values on both sides.

## Exact implementation and two examples

Run `python3 -IS tickets.py`. The program uses arbitrary-precision integers and fractions. It checks every deletion and the sufficient price conditions directly on the final count matrices. On 500 deterministic random profiles, 28 require a split. The following separate instance exercises two splits at the same level.

Take stocks $(2,3,4)$ with rows $(8,1,1),(5,1,1),(1,8,1),(1,5/2,1)$. At $t=5$ the pre-advance counts are $h=(1,1,2,1)$, $x=(0,0,0,3)$. The deficit is one. Advancing at bid five would add five positions and advancing at bid $5/2$ would add two. Freeze first at five and then at $5/2$. Add one filler at the first agent. The certificate is
$$
(A+C, A, 2B, B+3C),\qquad (p_A,p_B,p_C)=(5,5/2,1).
$$
The second example has four columns with rows $(2,1,1,1),(3,3,1,1),(1,4,4,1)$ and stocks $(N+1,N+37,N+19,5N+17)$ for $N=10^{24}$. The algorithm finds a certificate at level $4666666666666666666666728$ without enumerating the individual items.
