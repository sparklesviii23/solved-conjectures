# Adding one exceptional item to a two-type instance

Take $m$ copies of $A$, $k$ copies of $B$ and one item $C$, with strictly positive additive valuations. All statements here allow arbitrary numbers of agents and ordinary goods. They are sufficient conditions for joint EFX and Pareto optimality. They leave intermediate values of $C$ unresolved.

## 1. A direct theorem with a small exceptional item

For each agent $i$, let $d_i$ be the smallest **positive** difference between values of two ordinary bundles in the box $[0,m]\times[0,k]$ of integer counts. Suppose
$$
0<v_i(C)<d_i
$$
for every $i$. Then a complete EFX and Pareto optimal allocation exists.

In particular this works for all $m,k$ when each agent separately has a unit $u_i>0$ in which their $A,B$ values are positive integers and $0<v_i(C)<u_i$. There is no common upper bound on the integer entries, and the agents need not agree on the order of $A,B$.

**Proof.** Obtain a two-type EFX and Pareto optimal allocation of the ordinary goods by [Davidiuk, Dementiev, Ignatiev and Sagunov](https://arxiv.org/abs/2601.03438). Its strict envy graph has no directed cycle, since rotating bundles on such a cycle would Pareto improve. Choose a slot nobody envies. Add $C$ there. Every observer regards $C$ as the least valuable good in the resulting bundle, so the largest deletion value there equals the previous value. This proves EFX.

In a Pareto improvement no agent could lose any ordinary utility. Even receiving $C$ cannot offset a positive loss. By ordinary Pareto optimality every ordinary utility must then stay fixed. The previous recipient of $C$ must keep it, making a strict improvement impossible. $\square$

## 2. A more flexible price test

We spell out a useful strengthening since the minimum positive difference can be very small. Normalize each row to $(1,b_i,c_i)$ with $b_i,c_i>0$. Write $U_i(a,b)=a+b_i b$ and $p(a,b)=a+\beta b$ for some $\beta>0$.

Suppose an ordinary EFX allocation $X$ has the **proper** structure of the two-type paper. After possibly interchanging $A,B$ and ordering the normalized rows, $b_i$ are nondecreasing. There is an index $t$ with $\beta=b_t$ such that earlier agents have no $B$ and later agents hold strictly fewer than $\beta$ copies of $A$. The cited paper constructs such allocations by split allocations or reallocations on its preprocessed domain. The test below needs only the indicated structure, which can also be verified directly.

For each ordinary bundle $Y$ write $\Delta a,\Delta b$ for its changes in counts from $X_i$. Then
$$
U_i(Y)\ge U_i(X_i)\implies p(Y)\ge p(X_i),
$$
with strict price increase for a strict utility increase. For early agents $\Delta b\ge0$ and $b_i\le\beta$, so the price change dominates the utility change. The same holds for late agents when $\Delta b\le0$. For a late agent with $\Delta b>0$ the price change is strictly positive by the bound on their current $A$ count. At $t$ price equals utility. Thus $X$ is Pareto optimal.

For candidate recipient $h$, first test directly that adding $C$ to $X_h$ preserves EFX. For this it suffices that $X_h$ be unenvied and every observer value $C$ weakly below every item in $X_h$. Now form the following numbers, ranging over all ordinary bundles in the supply box.
$$
D_h=\min_{Y:\ U_h(Y)\ge U_h(X_h)+c_h} (p(Y)-p(X_h)),
$$
$$
R_j=\max_{Y:\ U_j(Y)+c_j\ge U_j(X_j)} (p(X_j)-p(Y)).
$$

Use $+\infty$ for an empty minimum. If $D_h>\max_{j\ne h} R_j$, the resulting allocation is Pareto optimal. Indeed if the exceptional item moves to $j$, the old holder must gain price at least $D_h$. The new holder can release at most $R_j$, and everyone else must weakly increase in price. This contradicts conservation of total price. If $C$ stays fixed, ordinary Pareto optimality suffices.

At equality the same conclusion holds if every attaining choice for $h$ and every possible attaining new holder gives equality in its respective utility constraint. In this case all other agents must keep their prices, hence their utilities, and strict improvement is impossible.

**Corollary.** If the proper threshold is an integer and $c_i<\min(1,b_i)$ for every agent, one can always add $C$ to an unenvied slot. In fact $D_h>0$, and $R_j=0$ for every $j$. A price decrease would be at least one, and in all cases where price can decrease the ordinary utility change is at most the price change. Thus $C$ cannot fund any price decrease. This requires integrality only at the supporting threshold.

For instance, take any $q\ge1$, stocks $(2q,q,1)$, and two agents with normalized rows $(1,2-\varepsilon,1/2)$ and $(1,2,1/2)$, where $0<\varepsilon<1/2$. Give the first agent all $A$ and the second all $B$. This is an ordinary envy-free proper allocation with threshold two. The corollary applies even though the first agent's positive difference between two $A$ and one $B$ is arbitrarily small.

## 3. A stand-alone large item

Fix a prospective holder $h$. On the other agents alone, compute an EFX proper allocation $X$ of all ordinary goods. Use its notation $p,\beta$ as above and let $P=\max_{j\ne h}p(X_j)$. If
$$
c_h>\max\{U_h(a,b):0\le a\le m,\ 0\le b\le k,\ a,b\text{ integral},\ a+\beta b\le P\},
$$
then assigning the singleton $C$ to $h$ completes an EFX and Pareto optimal allocation. In particular it suffices to have $c_h>P\max(1,b_h/\beta)$. No restriction is needed on how the **other** agents value $C$.

Indeed $h$ does not envy any assigned bundle, and deleting the singleton leaves nothing. If $C$ moves to $j$, all other ordinary agents must retain at least their old prices, leaving at most $p(X_j)\le P$ in ordinary price for $h$. This cannot compensate $h$. If $C$ stays with $h$, any nonempty transfer to $h$ violates price conservation, and without such a transfer the ordinary allocation is already Pareto optimal.

For example, with $2s+1$ agents and stocks $(2qs,qs,1)$, take $s$ ordinary agents of ratio $b_i\le2$ and $s$ of ratio $b_i\ge2$, one high agent having ratio exactly two. Give each low agent $2q$ copies of $A$ and each high agent $q$ of $B$. The threshold is two, the ordinary allocation is envy-free, and the last agent can take $C$ whenever $c_h>q\max(2,b_h)$. This threshold can be a factor of order $s$ smaller than the value of all ordinary goods to $h$.

## 4. Arbitrary value of the singleton when ordinary values are proportional

Suppose all agents agree on the ratio $b_i=b$, with unrestricted $c_i>0$. Then a complete EFX and Pareto optimal allocation exists for every $m,k,n$. The following proof also allows arbitrarily many ordinary types, provided that positive rescaling makes all ordinary valuations identical across agents.

Use the common values as scores for ordinary goods and score $C$ at $c^*=\max_i c_i$. Sort **all** goods by nonincreasing score. Assign each in turn to a bundle of smallest current total score, starting with $n$ empty bundles. For any nonempty finished bundle, its last addition was its lowest-score item. The score before that addition was at most every final score. Hence the score of every one-item remainder from any bundle is at most every final score.

Now assign the bundle containing $C$ to an agent attaining $c^*$ and match all remaining bundles arbitrarily. Every agent values their own bundle exactly at its score, and every agent values every remainder at most at its score. This proves EFX. The total normalized utility is maximum, proving Pareto optimality.

The same argument permits additional exceptional items with unrelated values whenever the score-sorted partition admits a matching of every bundle to an agent attaining the maximum normalized value on each of its items. In particular with one exceptional item the matching is automatic.

## 5. Replacing a block of ordinary goods by the singleton

Fix nonnegative integers $a,b$ with $a+b>0$. Consider the two-type instance with supplies $(m+a,k+b)$. Suppose it has an EFX and Pareto optimal allocation with an agent $h$ holding at least $a$ items of type $A$ and $b$ of type $B$, and suppose

$$
c_h\ge a+b b_h,\qquad c_j\le a+b b_j\quad(j\ne h).
$$

Then the original three-type problem has a complete EFX and Pareto optimal allocation. In particular this gives an unconditional family with **arbitrary** relative values for $A,B$. If all agents value $C$ exactly as $a\ge1$ copies of $A$, it suffices to have $m+a>n(a-1)$, regardless of $k$ or the $b_i$. Indeed some bundle in every two-type solution must contain at least $a$ copies. One can exchange the roles of the types as well.

**Proof.** Replace the indicated subbundle at $h$ by $C$. The owner's value only increases. Other agents see no increase in deletion values from this bundle. Deleting any ordinary item was already a possible deletion. Deleting $C$ now is equivalent to deleting the entire indicated subbundle before, which is dominated by deleting a single one of its items.

If there were a Pareto improvement, expand $C$ back into the indicated subbundle at its new holder. If the holder did not change, every change in utility stays the same as in the purported improvement. If the holder changed, the former holder loses a weakly less valuable item in the expanded comparison, and the new holder gains a weakly more valuable one. Every weak and strict improvement transfers to the original two-type allocation, which is impossible. $\square$

## 6. A whole interval of exceptional values

Assume $b_i$ are positive integers and $a<c_i<a+1$ for every $i$, with $a$ a common nonnegative integer. The following two tests use different expanded instances.

* Solve the ordinary instance $(m+a,k)$. If an unenvied bundle contains at least $a$ copies of $A$, replace $a$ of those copies by $C$.
* Alternatively solve $(m+a+1,k)$. If a bundle held by an agent who envies nobody contains at least $a+1$ copies of $A$, replace $a+1$ of those copies by $C$.

Either successful test produces a complete EFX and Pareto optimal allocation.

In the first test, the holder gains utility. Removing $C$ from their new bundle leaves a subset of the old bundle. Removing any other item reduces the observer's value by at least one, more than the increase $c_i-a$ due to replacement. The old bundle was unenvied. In the second test, the holder loses strictly less than one unit. They previously covered every deletion from every other nonempty bundle with at least one unit of slack by integrality and absence of envy. The other observers see no increase in deletion values, by the argument in Section 5.

For Pareto optimality, suppose $C$ changes hands in a Pareto improvement. Its old holder must gain at least $a+1$ ordinary units, and its new holder can lose at most $a$ ordinary units. Expanding $C$ again therefore gives a Pareto improvement of the ordinary instance. The old holder improves strictly in the first test, and the new holder improves strictly in the second. If $C$ does not change hands, all utility changes transfer exactly.

For example, the first test always succeeds when $a=0$. For $a\ge1$, it also succeeds if
$$
m+a\ge n(a+k\max_i b_i+1).
$$
Indeed the most $A$-rich bundle contains at least $a+k\max_i b_i+1$ copies. Every agent must have ordinary value at least $a+k\max_i b_i$ by EFX. Consequently every agent has at least $a$ copies of $A$, and an unenvied bundle exists by Pareto optimality. The conditional two tests also work with much smaller stocks when their stated conditions hold.
