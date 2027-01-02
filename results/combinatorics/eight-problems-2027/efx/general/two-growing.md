# Two growing supplies and a third of arbitrary size

**Theorem.** Fix any positive real additive valuation matrix on finitely many agents and three types $A,B,C$. There is an integer $K$ depending only on the matrix such that a complete EFX and Pareto optimal allocation exists whenever **at least two** of the stocks are at least $K$. There is no restriction on the third stock.

Equivalently, if counterexamples exist for a fixed matrix, their second-largest stock is bounded. Fractional Pareto optimality can fail in this regime, as shown by [the two-extra-copy example](../threshold.md). We give a proof with ordinary Pareto optimality. The bound is existential and need not be uniform in the valuations.

## Reduction

Suppose otherwise. There is a sequence of counterexamples on which, after taking a subsequence and permuting the names, the stocks $m,k$ of $A,B$ both tend to infinity. By the [abundant goods theorem](../abundant.md) we may assume that the stock of $C$ is bounded. Pass to a subsequence on which this stock is fixed at $s$ and $m/(m+k)$ converges to $\theta\in[0,1]$.

Write $n$ for the population and $b_i=v_i(B)/v_i(A)$. We first choose a **fixed** price ratio $\beta$ equal to some $b_i$, with prices $1,\beta$ for $A,B$. Write
$$
L=\{i:b_i<\beta\},\qquad T=\{i:b_i=\beta\},\qquad H=\{i:b_i>\beta\},
$$
with sizes $l,u,h$ respectively. In particular $u>0$. Scale each valuation independently so the values on $A,B$ are
$$
(1,b_i)\text{ in }L,\qquad (1,\beta)\text{ in }T,\qquad (\beta/b_i,\beta)\text{ in }H.
$$
Write $c_i$ for the resulting value of $C$, and $c=\max_i c_i$. The price of $C$ will be $c$. All values are bounded above by prices.

Our starting point will be fractional allocations of just the ordinary goods $A,B$, identical within each group. The following three requirements are important.

* Members of $L$ receive only $A$ and members of $H$ only $B$. Each receives a divergent quantity whenever the respective group is nonempty.
* Each member of $T$ receives divergent quantities of **both** ordinary goods.
* For every observer the difference between the value of their assigned bundle and that of each bundle in a different group tends to positive infinity.

Consequently any bounded change in each ordinary count per person and any distribution of the $s$ additional goods preserve absence of envy across groups for all sufficiently late terms.

## Choosing the pivot and separating the groups

For $p>0$ put
$$
f(p)=\frac{n\theta}{\theta+p(1-\theta)} .
$$
There are two possibilities. First there may be a bid $\beta$ with $l\le f(\beta)\le l+u$. Otherwise $0<\theta<1$ and there are two consecutive distinct bids $\beta<\gamma$ and a number $p_0$ strictly between them such that $f(p_0)=l+u$, counting all agents with bids at most $\beta$. Indeed $f$ is continuous and nonincreasing while the number of bids passed increases in jumps. More explicitly take the first bid where $f$ is at most the cumulative count. If $f$ there is less than the preceding count the intermediate value theorem applies on the preceding gap. For $\theta=0,1$ the first possibility holds at the least or greatest bid respectively.

**A bid satisfying the inequalities.** Put
$$
x=(m+\beta k)/n,\qquad a=m-lx,\qquad b=\beta k-hx .
$$
We have $a+b=ux$, and the limits of $a/x,b/x$ are both nonnegative. They describe the ordinary prices left for $T$ after allocating price $x$ to each pure agent.

If both limits are positive, give each pure agent price $x-\sqrt x$ in its own ordinary type, and distribute the remaining ordinary goods equally in $T$. When there are pure agents their price is below that of a member of $T$ by a divergent amount. Every pure observer discounts a positive linear quantity of the other type in any opposing group. This dominates the $O(\sqrt x)$ price differences, proving the requirements. If all agents lie in $T$, equal division alone suffices.

Suppose $a=o(x)$. The sign of $a$ may change along the sequence. If $l>0$, set
$$
W=\sqrt{x(1+|a|)},\qquad z=x-W,
$$
and give each member of $L$ price $z$ in $A$. If $l=0$ put $z=x$. The remaining quantity of $A$ is $a'=m-lz$. It tends to infinity and is $o(x)$, since $W$ dominates $|a|$ when $l>0$, and $m$ itself diverges when $l=0$. Define
$$
y=\frac{nx-lz}{u+h},\qquad r=\sqrt{a'}.
$$
Give each member of $H$ price $y-r$ in $B$ and share all remaining goods equally in $T$. Each tie agent gets $a'/u$ copies of $A$ and total price $y+hr/u$, so its quantity of $B$ is asymptotic to $x/\beta$.

The tie agents now cover every pure group by a divergent price margin whenever that group is present. Every comparison by a pure observer against the other pure group, or by $L$ against $T$, has a positive linear discount and only $o(x)$ price difference. For $i\in H$ against $T$, the discount is $(1-\beta/b_i)a'/u$, which dominates the price difference $(1+h/u)r$. This proves all requirements even if the inventories approach the limiting split from its unfavorable side. If $b=o(x)$, use the same argument with the roles of the ordinary types interchanged, pricing in units of $B$. Rescaling back multiplies price margins by a fixed positive number.

**An interior crossing between bids.** Choose the lower endpoint $\beta$ in the second possibility above. Put $N=l+u$ and $x=m/N$. We have $h>0$ and $k/h\sim x/p_0$. Take $W=\sqrt x$ copies of $B$ for $T$ in total, distributing the rest equally in $H$. Put
$$
y=(m+\beta W)/N,\qquad r=\sqrt W .
$$
Give every member of $L$ exactly $y-r$ copies of $A$ and share the remaining $A$ and reserved $B$ equally in $T$. The latter agents have price $y+lr/u$. Their advantage over $L$ is divergent if $L$ is present, and for $i\in L$ the discount $(\beta-b_i)W/u$ dominates that advantage. In $L$ and $T$ the ordinary counts per member are $x+o(x)$ of $A$ and $o(x)$ of $B$. Each member of $H$ gets $x/p_0+o(x)$ of $B$. All comparisons between these two sides have positive linear margins, since their bid ratios lie strictly on opposite sides of $p_0$. This completes the pivot construction.

## Rounding away from the tie group

Choose an agent $w$ with $c_w=c$. If $w$ belongs to a pure group, give them all $s$ copies of $C$. Otherwise reserve these copies for the tie group. For every pure group with no additional goods, round its common ordinary count to the same integer at every member. For the pure group containing $w$, use a common rounded count $K_0$ and modify only the count at $w$. In units of this group's ordinary price write $v$ for the price of $C$. Give $w$ exactly
$$
K_0-\lceil s v-\min(1,v)\rceil
$$
ordinary items if $s>0$. If $s=0$ leave the count unchanged. With $s>0$ the price at $w$ lies in $(K_0-1,K_0+\min(1,v)]$ in these units. Every deletion there leaves at most $K_0$, and every deletion at a peer leaves at most $K_0-1$. This gives internal EFX because every participant attains their price. The ordinary changes are bounded and nonnegativity follows eventually.

The tie group takes all remaining ordinary items. Its two per-person averages still diverge and differ by bounded amounts from the fractional prescription. It remains to split its goods within bounded deviations from these averages, preserving internal EFX and the desired efficiency.

## The tie group

Divide all prices and rescaled valuations by the lower ordinary price. The two ordinary prices are now $1$ and $\rho\ge1$. Every tie agent has exactly these values. Denote the two available counts in this group by $M,J$ respectively, and write $v$ for the rescaled price of $C$. Use $s'=s$ if $w\in T$ and $s'=0$ otherwise. In the case $u=1$ the unique tie agent simply receives all goods of this group.

**No additional goods here, or $v\ge1$.** Give the $s'$ additional goods to $w$ if any, then assign the price-$\rho$ goods as evenly as possible. Distribute the unit goods to minimum-price bundles. Before the unit goods the spread in prices is bounded, so the diverging unit supply eventually makes it at most one. For example, until all bundles reach the old maximum, at most a bounded number of additions is needed. Thereafter the spread stays at most one. The unit counts differ by bounded amounts as well. This gives internal EFX by price, and all owners attain their prices.

In the rest of the proof $s'>0$, $0<v<1$ and $u\ge2$.

**Nonintegral $\rho$.** Give all $s'$ extra goods to $w$. We can arrange integer ordinary counts so that $w$ has minimum total price and all peers have prices at most one higher. This is sufficient since the peers hold only ordinary goods. Here are details accounting for the fixed totals of both types.

Start by dividing each ordinary stock as evenly as possible, giving each member a price differing from the mean by a bounded amount. Suppose first that $\rho$ is irrational. Prescribe target prices with the correct sum and every peer exactly $1/2$ above $w$. For each peer approximate the required change by $a+b\rho$ with $a,b$ integers, with error less than $1/(8u)$. The coefficients can be bounded independently of the stocks. Indeed there are only finitely many required changes for these balanced starts, and $\mathbb Z+\rho\mathbb Z$ is dense. For the latter fact, two of sufficiently many fractional parts of multiples of $\rho$ lie arbitrarily close, giving a nonzero group element of arbitrarily small absolute value. Its multiples suffice. Apply the opposite count changes at $w$. Each peer's final difference above $w$ is strictly between zero and one. Counts eventually remain nonnegative.

Now let $\rho=a/b$ in lowest terms with $b\ge2$. Measure ordinary prices in units of $1/b$. Set $D=bM+aJ$ and $e=b s'v$. Seek integer ordinary totals $q$ at $w$ and $q_i$ at each peer satisfying
$$
q+\lceil e\rceil\le q_i\le q+\lfloor e+b\rfloor,\qquad
q+\sum_{i\ne w} q_i=D .
$$
The integer interval for each peer has width at least one. As $q$ increases by one, the achievable total intervals shift by $u$ and each has width at least $u-1$. Thus every integer total is covered, with differences between the ordinary totals bounded. Starting from the balanced division, realize each peer's bounded integer price correction as $bA+aB$ with bounded signed integers $A,B$ by Bézout's identity. Apply the opposite count changes at $w$ as before. This gives the required prices and bounded deviations.

**Integral $\rho$.** For the moment replace the ordinary goods by $D=M+\rho J$ identical coins of value one. Write $v_i'$ for each tie member's value of $C$ in these units, so $0<v_i'\le v$ and $v_w'=v$. We give an explicit allocation with the following protection. Each agent other than $w$ receives fewer than $1/v$ copies of $C$. All agents receive either of two consecutive coin counts apart from the possibly smaller count at $w$.

For $0\le f\le\lfloor D/u\rfloor$ define
$$
q(f)=\left\lfloor\frac{D-f}{u-1}\right\rfloor,\qquad
S(f)=\left\lceil\frac{q(f)-f}{v}\right\rceil .
$$
Take the **smallest nonnegative** $f\le\lfloor D/u\rfloor$ with $S(f)\le s'$, if such an $f$ exists. If no such $f$ exists, give $w$ exactly $f=\lfloor D/u\rfloor$ coins and all $s'$ copies of $C$, with $f+1$ coins at each peer. Indeed in this case $q(f)=f+1$ at the upper endpoint and $s' v<1$. Every agent covers all deletions.

When the smallest feasible $f$ exists, it is positive for large $D$. Give $w$ exactly $f$ coins and balance the others' coins, so each has $q=q(f)$ or $q+1$. Put $S_0=S(f)$, $S_1=\lceil(q-f+1)/v\rceil$. First suppose $s'<S_1$. Give $S_0$ copies of $C$ to $w$. Its price is in $[q,q+v)$ and all other prices lie in $[q,q+1]$. Insert the remaining $s'-S_0$ copies of $C$ one at a time into minimum-price bundles. There are fewer than $1/v$ such insertions because $S_1-S_0\le\lceil1/v\rceil$. In particular no peer with $q+1$ coins ever gets one. At level $q$, every deletion was initially covered in price, and adding to a minimum-price slot preserves the property that every deletion costs at most the minimum price.

To see EFX with actual values, an agent with $v_i'=v$ attains the price bound. For a tie agent with $v_i'<v$, measure price in units of $C$ at $v$ and the observer's utility in their own units of $C$. Every remainder has at most $q$ coins, because a slot with $q+1$ coins got no extras and $f\le q$. The observer holds at least $q$ coins, each with a nonnegative premium $1/v_i'-1/v$ over its price in these units. Copies of $C$ have no premium. Hence price coverage implies the required utility coverage.

If $s'\ge S_1$, minimality gives $s'<S(f-1)$, so $q(f-1)=q+1$. Give $w$ just $f-1$ coins and all $s'$ copies of $C$. Every peer now has $q+1$ coins, as the floor increased when one coin was added to their total. The price of $w$ lies in $[q,q+1)$, giving EFX.

In all cases coin counts differ by bounded amounts since $s'$ is fixed. Give each tie agent a nearly equal share of the $J$ expensive items and subtract $\rho$ coins for each such item from their coin allocation. The remaining counts are $M/u+O(1)$ and eventually nonnegative. This substitution preserves ordinary utilities and only increases possible deletion amounts, so all physical comparisons hold.

## Efficiency

Except in the integral case where some copies of $C$ may go to agents valuing them below price, every agent attains the price bound on every assigned good. Thus fractional Pareto optimality follows in those cases. In the remaining case use the same prices and consider any weak improvement by integral goods. Every agent outside $T$, and every agent in $T$ valuing $C$ at price, must receive weakly greater price and strictly greater price for a strict utility gain.

For any other agent in $T$, let $d$ be the change in ordinary price, an integer since both physical ordinary prices are integers in these units. Let $j$ be the original number of copies of $C$ and $j'$ its new number. If $j'\ge j$, then the price change $d+v(j'-j)$ is at least the utility change. If $j'<j$ and utility did not fall, then $d\ge1$ by strict positivity. The price change is strictly positive because $j<1/v$. Summing prices excludes a Pareto improvement. Together with the cross-group comparison margins this contradicts the counterexample sequence, proving the theorem. $\square$

## Exact rounding check

Run `python3 -IS efx/general/two-growing.py` from the research directory. It exercises the nonintegral rational rounding on 4,000 deterministic tie groups, directly checking the two stock totals, additional allocation, price guarantees and deletion inequalities. It does not test the subsequence argument or the irrational case.

## A single growing supply and arbitrary integer price cutoffs

**Corollary.** Fix a type of ordinary coin and normalize every agent's coin value to one. In addition to $m$ coins there are $s$ copies of $C$, and any number of other types $g$ with stocks $k_g$. Assume for each $g$ there is an integer price $P_g\ge1$ and an agent $j(g)$ satisfying
$$
v_{j(g)}(g)\ge P_g,\qquad v_i(g)\le P_g\quad(i\ne j(g)).
$$
Thus the interval from second-highest to highest value of $g$ need only contain a positive integer. No such restriction applies to $C$. All valuations are strictly positive. Write
$$
v=\max_i v_i(C),\qquad H_i=\sum_{g:\, j(g)=i} P_g k_g,\qquad
D=m+\sum_i H_i .
$$
A complete EFX and Pareto optimal allocation exists if
$$
D/n\ge \max_i H_i+s v+1 .
$$
In particular, for fixed other stocks this gives a sufficient bound on the number of coins.

**Proof.** The case $n=1$ is immediate. First replace every item of type $g$ by $P_g$ coins, giving $D$ coins in total. Apply the integral construction in the tie group proof with everyone in that group. We verify its finite size requirements. Put $H=\max_i H_i$.

* When $s=0$ or $v\ge1$, give all $C$ items to a maximizing agent and add the coins to minimum-price slots. The supply suffices to bring all slots up to the initial maximum $sv$, since this takes at most $(n-1)\lceil sv\rceil$ coins. The final spread is at most one, so even the holder of $C$ gets at least $D/n-1-sv\ge H$ coins.
* When $s>0$ and $0<v<1$, use the formula above with $u=n$ and $s'=s$. If no feasible $f$ exists, every coin count is at least $\lfloor D/n\rfloor\ge H$. Otherwise $q(f)-f\le sv$ implies
$$
f> D/n-\frac{n-1}{n}(sv+1)\ge H.
$$
Thus $f$ is positive, as needed, and even a count of $f-1$ is at least $H$.

Recreate every $g$ at $j(g)$, taking $P_g$ coins back per copy. For any observer the surplus over coin value on these restored items is nonnegative in their own slot and nonpositive elsewhere. A deletion of a restored item takes away at least one virtual coin in the comparison. More explicitly, any remainder in a different slot has value at most that of its expanded version, which is covered by the virtual deletion inequalities. Own utility only increases. This proves EFX.

For efficiency the price change $d$ on the ordinary part, including all $g$ items, remains integral. It is at least the utility change on that part, since the total premium for any observer over the ordinary prices was already maximized in their own bundle. At $C$ price $v$, the same argument as in the efficiency proof applies. Any observer valuing $C$ below price holds fewer than $1/v$ copies, so giving up one or more requires an ordinary price increase of at least one for a weak improvement. This proves Pareto optimality. $\square$

When every noncoin type has maximum value at least one, there is a separate simple test without any integer cutoff. Give each type to a maximizing agent at price equal to the maximum, and fill up cheapest slots using the coins. It suffices that the coin supply brings every slot to the original largest price. The final spread is then at most one, every deletion costs at least one, and owners attain prices. This even gives fractional Pareto optimality.
