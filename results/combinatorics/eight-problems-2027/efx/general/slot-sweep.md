# Assignment changes in the two-lower-type sweep

This extends the method in [two-levels.md](two-levels.md) to some instances with more upper-slot compositions. The price sweep uses the critical-event argument of [Song, Sections 3–5](https://arxiv.org/abs/2612.43424) but the upper allocation is now a matching.

## Statements

Partition the upper goods into $n$ labeled slots, with empty slots permitted. Each observer values each upper good at least as highly as each of the two lower types $b,c$. Assume each observer values any remainder obtained by deleting one item from an upper slot at most as highly as every upper slot. This holds automatically if the upper goods are put in slots of size at most one. Lower stocks are arbitrary. Take positive values of both lower types, normalize by $v_i(b)$ and let
$$
\rho_i=v_i(c)/v_i(b),\qquad H_{ij}=v_i(\text{upper slot }j)/v_i(b).
$$
A complete EFX allocation exists, respecting the slots, under **either** of these hypotheses.

1. For the finite set of prices $E\in\{\rho_i:i\in N\}$, the assignment problems with entries
$$
W_{ij}(E)=H_{ij}\min(1,E/\rho_i)
$$
have a common maximizing perfect matching.
2. There are at most three distinct upper-slot valuation vectors. For each observer $i$,
$$
\max_j H_{ij}-\min_j H_{ij}\le\max(1,\rho_i).
$$

For example, the first test permits fewer than $n$ upper goods of two types, followed by two lower types of any multiplicities. An elementary sufficient condition for it is an ordering of agents and slots such that whenever $i$ precedes $i'$ and $j$ precedes $j'$, one has
$$
H_{ij}-H_{ij'}\ge H_{i'j}-H_{i'j'}\ge0,\qquad
(H_{ij}-H_{ij'})/\rho_i\ge (H_{i'j}-H_{i'j'})/\rho_{i'}.
$$
Indeed, the minimum of the two scaled differences for $i$ dominates that for $i'$, so an inversion can be removed without lowering the objective. The matching test itself allows different rankings of upper slots. One can implement it by maximizing the sum of all the breakpoint matrices and comparing to the sum of their individual optimum values.

The second test permits, for example, exactly $n$ upper goods of three types lying for each agent between their better lower good and twice its value. This gives five types in total and permits arbitrary disagreement on the rankings within both tiers.

## Proof

Assume positive stocks of each lower type, since a single lower type can be inserted at unenvied roots. As in the preceding note, it suffices to check deletions of lower items. At price $E>0$ put $\lambda_i=\max(1,\rho_i/E)$. Choose an assignment $a$ maximizing $\sum_i W_{i,a(i)}(E)$, where $W_{ij}=H_{ij}/\lambda_i$. Take nonnegative slot prices $p_j$ satisfying
$$
p_j\ge p_{a(i)}+W_{ij}-W_{i,a(i)}.
$$
For existence, use the longest paths with these edge lengths from a new source with zero edges to all slots. Positive cycles are ruled out by optimality. This gives the componentwise smallest nonnegative prices. The feasible set is the same for all maximizing assignments. Indeed, summing the inequalities along any other maximizing assignment forces equality in every one of them, so the two assignments yield the same buyer surpluses. It follows that the smallest prices are independent of the assignment. They vary continuously with $E$. For each fixed assignment they are maxima over finitely many simple paths, and the closed sets of prices on which each assignment is optimal cover the domain, with the formulas agreeing on overlaps.

At any such prices and assignment, buyer $i$ starts at $p_{a(i)}$, and buys $b$ if $\rho_i<E$ or $c$ if $\rho_i>E$. At equality either choice is allowed. As before the unit prices are $1,E$. Put
$$
S_i=H_{i,a(i)}-\lambda_i p_{a(i)}.
$$
Then the value of every slot bundle $X$ to $i$ is at most $S_i+\lambda_i\pi(X)$, where $\pi(X)$ is its starting price plus the cost of all purchases. There is equality on the owner's bundle. Thus every state of the timetable is EFX, by the same reasoning as in the two-level proof, and its insertion bound applies unchanged for $E\ge1$.

Under hypothesis 1 keep the same maximizing matching throughout. Indeed for any other assignment, the difference between the two objective values is linear between consecutive breakpoints, proportional to $E$ before the first and constant after the last. Under hypothesis 2 allow all maximizing assignments.

Use the same alternatives (P), (Q) and compatibility as in [two-levels.md](two-levels.md). At $E=1$ either some world is compatible, or we can orient the ordinary names to get (P). Swapping the names corresponds to $E\mapsto1/E$ and multiplying every assignment entry by the same positive factor $1/E$ at corresponding old price $E$. Thus either hypothesis survives, and at price one the smallest prices do not change. At large $E$ every buyer takes $b$ and we have (Q).

In the absence of a compatible world, some $E\ge1$ admits both a (P) and a (Q) world. In detail, for fixed matching and side choices the admissible set is closed on the compact sweep interval, and scheduled times are continuous there or identically infinite. The strict cases (P) and (Q) partition that set into two relatively open, hence relatively closed, pieces. The finite unions of the pieces over all matchings and sides cover the interval, and connectedness gives the intersection.

At this same $E$ connect those two worlds by single changes. First change the sides of indifferent agents one by one. Then, if necessary, adjust the matching in simple cycles of slot types. In fact draw one edge from each agent's present type to its desired type. The degrees balance. On a simple directed cycle give the selected agents the next upper slots. Every such edge is tight by the common dual prices, hence the reassignment stays optimal. Types of equal valuation have equal prices. Thus relabeling copies within types has no effect, and removing these cycles gets to the second world. There is some step from (P) to (Q).

A change of side is the one-buyer event in the two-level proof, with that buyer's actual starting price and surplus. The proof uses only the price bound, owner equality for the chosen ordinary type, and the insertion bound. All three are still available.

For a matching change we are under hypothesis 2. A cycle of at most three types either leaves both multisets of starting times the same, which cannot change (P) into (Q), or exchanges one starting time for one other between the two sides. The $c$ side must be delayed and the $b$ side advanced, since the reverse change preserves (P). The delay $D$ is at most $E$, because
$$
p_j-p_k\le\max_i (W_{ij}-W_{ik})\le E
$$
by the inequality of the buyer assigned slot $j$ and the spread hypothesis. Hence the counting argument for the $D\le E$ exchange in the two-level proof applies. At the next unfilled $c$ purchase of the first world the second world has at least its full $c$ stock due, because the delay loses at most one such purchase. Thus by (Q) the second world has more than its $b$ stock due at this time. The first world has fewer than that stock due by (P), and the difference is at most $\lceil D\rceil$. At most $\lceil D\rceil-1<E$ extra copies of $b$ need inserting. This gives a complete EFX allocation. $\square$

More generally the last argument works without the spread assumption if the particular changing cycle has the same two count bounds at the first world's next unfilled $c$ purchase. It leaves large jumps in demand from exchanges among several upper types untreated.

## Two ways to test the upper requirements by prices

The same proof works with two relaxations. They can be used separately or together. All prices and surpluses in the tests are from the actual sweep, including the matching changes.

**Unequal upper bundles.** Replace the blanket comparison of each upper deletion with every upper slot by
$$
\max_{j,\ x\in j} v_i(j-\{x\})/v_i(b)\le S_i+\lambda_i\min_j p_j
$$
for each $i$, whenever the sweep is used. It suffices that every upper deletion is covered by some minimum-price upper slot, since its value is bounded by the right side. Ordinary states, both final base constructions and the insertion steps preserve this lower bound on utility. Thus every deletion from an unaugmented upper slot is safe.

For example, suppose the matching condition in Statement 1 holds. Take $k$ slots of a single upper item $P$, $s$ slots of $(q+1)Q$, and $n-k-s>0$ slots of $qQ$ for a second upper good $Q$, where $q\ge1$. Suppose at least $k+s+1$ agents value $P$ at least as highly as $q$ copies of $Q$. At least one such agent is assigned to a $qQ$ slot under any matching. The price inequalities of that agent imply that $qQ$ is a minimum-price slot. This slot covers every upper deletion. Thus arbitrary stocks of both lower types are allowed under these tests.

**Items that some observers value below the ordinary goods.** The assumption that all upper goods dominate both lower goods can be waived whenever at the relevant prices
$$
v_i(j-\{x\})/v_i(b)\le S_i+\lambda_i(p_j-E)
$$
for every observer $i$ and every physical item $x$ of any slot $j$ for which $v_i(x)<\max(v_i(b),v_i(c))$. This condition uses the orientation with $E\ge1$. For any slot that receives an ordinary purchase, its final price in an ordinary state or a base is at most $t+E$. Deleting such an item $x$ leaves at most $S_i+\lambda_i(t+E-E)$ by the displayed inequality, while items dominating both lower goods can be compared with deleting an ordinary good. For the insertion argument use the graph testing all physical items. A blocked source where the objection deletes such an upper item has, by the same estimate, $1+q_X+e_X>E$. This is precisely the bound required by the covering argument. Thus every comparison is covered.

Here is an explicit application without a common upper ranking. Let $u<n$ different upper items be put in separate slots, with all other slots empty. Assume the simultaneous matching condition and let
$$
R=\max_i\max\{\rho_i,1/\rho_i\}.
$$
Suppose at least $u+1$ agents each value **every** upper item at least $R$ times their own better ordinary item. The remaining agents need not rank the upper items above either ordinary type. At each price at least one of these $u+1$ agents has an empty slot. The smallest nonnegative prices of all empty slots are zero. Indeed their prices are equal and no slot can be cheaper, by the empty recipient's inequalities. Reducing all prices by their minimum preserves feasibility. The inequalities of the strong observer therefore give $p_j\ge R$ for every nonempty upper slot throughout $1\le E\le R$. Every agent has $S_i\ge0$ by comparison to an empty slot. Hence the last test holds, since deleting the single upper item leaves zero upper value. The sweep need only go up to $R$, where each buyer can choose $b$. The conclusion follows with no upper deletion condition on the other agents beyond these price tests.
