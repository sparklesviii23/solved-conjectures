# A finite decision procedure for fixed three-type valuations

**Theorem.** For any fixed strictly positive real additive matrix on three good types, the set of inventories with no complete EFX and Pareto optimal allocation is a finite set together with finitely many arithmetic rays. Each ray has step $n$ in one coordinate and is constant in the other two, where $n$ is the number of agents. For real algebraic entries the description is computable. In particular one can decide existence over **all** stock vectors for that input matrix by a finite procedure, without supplying a search cutoff.

The result concerns each fixed matrix. It gives no uniform search bound independent of the valuations. Compare [Peng, Section 4](https://hexagonmath.org/pdf/2612.00534v1) on inventories for EFX alone. The extra ingredients for efficiency are the [two-growing-supplies proof](general/two-growing.md) and a bound on the ordinary coins needed in a possible Pareto improvement.

## A single free stock

First fix the entire inventory $F$ outside one distinguished type, and call items of that type coins. Scale each valuation independently to give a coin value one. Put
$$
W=\max_i v_i(F),\qquad D=\lceil W\rceil,\qquad K_1=n(nD+2).
$$
The following periodicity calculation actually allows any number of outside types.

For any EFX allocation the largest coin count exceeds the smallest by at most $D+1$. Indeed the poorest in coins must cover what remains after a coin deletion from the richest, and their other utility is at most $W$. Therefore with at least $K_1$ coins everyone has at least $(n-1)D+1$. With at least $K_1+n$ coins the bound improves by one.

Whenever all coin counts are at least $(n-1)D+1$, adding one coin to every agent preserves and reflects EFX and Pareto optimality. For EFX both compared values increase by one and every coin deletion was already available. For efficiency an old improvement can be translated forward. In the reverse direction, any weak improvement of the enlarged allocation allows each agent to give up at most $D$ coins, because the total outside utility available to them is at most $W$. Since the counts sum to a constant this also bounds each gain by $(n-1)D$. Thus if $n\ge2$ every improved bundle still contains a coin, allowing subtraction of a common round. Strict gains survive. For one agent the assertion is immediate.

It follows that the answer for $M$ coins is exactly that for $M+n$ for every $M\ge K_1$. The argument in reverse uses the coin-count bound to subtract a common round from any EFX and Pareto optimal allocation with $M+n$ coins. Thus only the counts below $K_1+n$ need testing. For fixed outside stocks, each such test is finite by enumerating allocations and their possible improvements.

## Making the two-growing threshold effective

It remains to compute a bound $K_2$ beyond which any **two** large stocks suffice for the three-type problem. Use the [linear test for abundant goods](threshold.md) to get $K_0$ when all three are large. We may now consider separately each possibility for a bounded stock $s<K_0$ of $C$, including zero, and each ordering of the ordinary types $A,B$.

For each of the finitely many possible pivot bids $\beta$ of the two-growing proof, keep its groups $L,T,H$, the ordinary prices $1,\beta$, maximal extra value $c$ after scaling and one designated maximizing agent $w$. We describe constants needed for its rounding. They can be found by finite searches without an explicit Diophantine approximation bound.

For a pure group, if it receives $C$, place all $s$ copies at $w$ with the adjustment prescribed in that proof. Otherwise divide the ordinary items equally. The absolute difference between any individual's prescribed ordinary count and rounding the original group average down is bounded by an explicit constant $P$, for example one plus the maximum of the two nonnegative adjustments, using zero adjustment at $s=0$. Empty groups are ignored.

For the tie group $T$, of size $u$, choose whether it receives $s$ or zero copies as in that proof. For every residue pair of the two ordinary counts modulo $u$, find **one** pair of nonnegative totals $M,J$ with those residues admitting the following certificate.

1. Every tie agent gets positive amounts of both ordinary types, and the allocation in the group is EFX.
2. Either all items are at their supporting values for their recipients, or the ordinary prices in units of the smaller one are both integers and every tie member valuing $C$ below its price has strictly fewer than $1/v$ copies, where $v$ is its price in those units.

Such certificates exist by the tie-group construction for all sufficiently large $M,J$. That construction uses only the group's two supplies, its fixed values and the fixed number of additional items. The unit-size group is immediate. Find the certificates by enumerating successively larger pairs in each residue class and their allocations, using exact comparisons. Hence the search terminates. Adding common rounds of either ordinary type preserves both conditions. All comparisons increase by equal amounts within the group since both types were present at every slot. The price argument in the two-growing proof applies globally, including after these translations.

Let $B$ be the largest ordinary total of either type over these finitely many certificates. Every pair of totals at least $B$ can be handled by the corresponding certificate and common rounds, keeping each ordinary count within $B$ of its tie-group average.

## A finite cover

For the selected pivot and $s$ let $E=B+n(P+1)+2$. Let $V$ be the maximum individual item value in the rescaling for this pivot. Test the following linear conditions on two real ordinary supplies $m,k$.

* Find a fractional division of the ordinary supplies, identical within each group. Use only $A$ in $L$, only $B$ in $H$, both in $T$, and require every permitted per-person quantity to be at least $E$.
* For every observer require their ordinary value advantage over every other group to be at least $V(4E+s)+1$.

For integer inventories satisfying this test, round the pure-group counts down and apply the specified adjustments. Each pure participant's count changes by at most $P+1$. The tie group's residual totals are at least $B$ of each type, since the total rounding error on either type is at most $n(P+1)$. Use the appropriate translated certificate. Each tie participant's final ordinary counts differ from the fractional prescription by less than $E$ in each coordinate. All cross-group comparisons are safe by the margin test. This proves EFX and Pareto optimality on the covered integer inventories.

Every sufficiently large **real** pair $m,k$ passes the test for some pivot. Otherwise a sequence of uncovered pairs with both stocks tending to infinity has a convergent subsequence of supply proportions. The fractional pivot construction in the two-growing proof applies unchanged to these real stocks. Its permitted quantities and all cross-group margins diverge, contradicting noncoverage.

Project the finitely many linear tests to the two stock coordinates. Test successively larger integer thresholds until the union contains the entire real quadrant above that threshold. This terminates by real coverage and is effective for real algebraic valuations as in [the abundant case](threshold.md). Take $K_2$ to be the maximum of $K_0$ and all thresholds so obtained.

Finally enumerate all pairs of stocks below $K_2$ and apply the single-free-stock procedure to the remaining type. Every exceptional inventory is on one of these slices. This proves the claimed description and the decision result. $\square$
