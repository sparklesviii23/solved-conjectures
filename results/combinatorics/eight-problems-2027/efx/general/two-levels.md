# Four types with a full layer of upper goods

**Theorem.** Let $n$ agents have nonnegative additive valuations. There are exactly $n$ upper goods of at most two types $A,B$, and arbitrarily many lower goods of types $b,c$. Assume each agent values each upper good at least as highly as either lower good. Then a complete EFX allocation exists, including all zero-value deletions. The relative orders of $A,B$ and of $b,c$ can vary independently across agents.

More generally, the upper goods may be prepartitioned into $n$ slots of two possible compositions $A,B$, provided that every one-item deletion from any upper slot is worth at most either upper slot to every agent. The conclusion respects the given slots, giving each agent one whole slot plus lower goods. This includes the case of one slot composition or of an empty slot as a composition. The upper bound on the number of goods is replaced by a bound on compositions.

The argument uses the price sweep and the large-price exchange construction of [Song, *EFX for three types of goods*, arXiv:2612.43424](https://arxiv.org/abs/2612.43424), in particular Sections 3–5 and 8–9. The point that requires a different argument is that a slot of composition $A$ is a **substitute** for a slot of composition $B$. Its incremental value need not dominate either lower good and may even be negative. We cannot simply apply the three-type EFX theorem to the difference.

## Reduction to two starting times

It is convenient to formulate a slightly stronger numerical claim. Give agent $i$ a real bonus $\alpha_i$ if their slot is one of the $k$ slots of composition $A$, and zero otherwise. Each agent must receive one slot. The ordinary goods $b,c$ have positive values $1,\rho_i$ respectively. It suffices that every agent covers all deletions of an **ordinary** item, treating slots as fixed.

In fact, normalize by $v_i(b)$ and take $\alpha_i=(v_i(A)-v_i(B))/v_i(b)$. The baseline value $v_i(B)$ cancels from each comparison. In a slot with an ordinary item, deleting an upper good cannot leave more value than deleting that ordinary item. In a slot without ordinary items use the hypothesis on upper-slot deletions. It is enough to prove the numerical claim for generic positive ordinary values and generic real bonuses. Arbitrary ties and zeros follow by continuity and finiteness of the allocations. For that limit one may perturb the numerical data (unscaled slot differences and ordinary values) independently, because the numerical claim tests only ordinary deletions. The upper deletions need only be checked in the original instance.

We can assume both ordinary stocks $N_b,N_c$ are positive. With only one ordinary type, assign the upper slots by any EFX permutation and insert the ordinary goods one by one at unenvied roots after eliminating strict envy cycles. With only one upper composition, any two-type EFX allocation of the ordinary goods works. For generic data let $0<k<n$ and, after perhaps swapping $A,B$, suppose at least $k$ agents have positive $\alpha_i$. Such an orientation exists by counting. Call a slot of composition $A$ a token. In Song's notation, form the following prices and bids at $E\ge1$:
$$
\lambda_i=\max(1,\rho_i/E),\qquad
\beta_i=\alpha_i/\lambda_i,\qquad
D=\text{the }k\text{th largest }\beta_i,\qquad
u_i=(\alpha_i-\lambda_i D)_+.
$$
Here $D>0$ always. Assign tokens to the $k$ highest bidders, breaking ties freely. Agent $i$ is a buyer of $b$ if $\rho_i<E$ and of $c$ if $\rho_i>E$, with either choice when equal. These choices give a world in the sense of Song's Section 3.

A token buyer starts at time $D$ and any other buyer at zero. Each buys repeatedly at their starting time and at intervals of the price of their chosen ordinary type, $1$ or $E$. Call the starting time plus the cost of the purchased goods the price $\pi(X)$ of the bundle. At a state of level $t$ all purchases due before $t$ have occurred, none due after $t$ have occurred, and purchases at $t$ are optional. Then $\pi(X)\ge t$ for every bundle, and the price after deleting any purchased ordinary good is at most $t$. Every observer's numerical value of any bundle $X$ is at most
$$
\lambda_i\pi(X)+u_i,
$$
with equality for its own buyer. These facts imply the required ordinary deletion inequalities at all states **without any condition $D\ge E$**. In physical units the normalized baseline must be added to both sides of the value bound.

## Sweeping the price

Write $\tau_d(q)$ for the $q$th scheduled purchase of type $d$, counting multiplicities, or $+\infty$ when there is no buyer. Stocks can be used up simultaneously if the intervals $[\tau_d(N_d),\tau_d(N_d+1)]$ intersect. Otherwise exactly one of
$$
(P)\quad \tau_b(N_b)>\tau_c(N_c+1),\qquad
(Q)\quad \tau_c(N_c)>\tau_b(N_b+1)
$$
holds. At $E=1$ the ordinary names can be chosen to give (P) unless already done. Renormalizing after this swap leaves buyers and bids at equal prices unchanged up to exchanging ordinary sides. At a sufficiently large $E$ all buyers buy $b$, giving (Q).

We may impose the generic comparisons of Song (2.2) on the bonus and ordinary-value data. Equivalently, to use the positive-valuation version of Song's critical-event lemma literally, replace the negative bonuses temporarily by very small distinct positive numbers, all below $\min(1,\rho_i)$ for their own agents and below the uniform lower bound on $D$ supplied by the $k$ positive bidders on $E\ge1$. Choose them generically. These replacements do not affect worlds, prices or purchases. They are only auxiliary data. Except in the large-price exchange below, comparisons use the true signed bonuses.

By Song's Lemmas 3.6 and 3.7, unless a compatible world exists, two worlds at the same $E>1$ give (P) and (Q). Either one indifferent buyer changes ordinary side with unchanged token holdings, or there is a token exchange. In the exchange, in world 1 satisfying (P), one $b$ buyer has a token and one $c$ buyer has none. In world 2 satisfying (Q) the same two buyers have the opposite token statuses. All other positions agree.

## An insertion bound

We spell out the form of Song's Section 4 used below. Suppose an EFX base has a number $t$, bundle prices $\pi(X)=t+e_X$ with $e_X\ge0$, at least one $e_X=0$, and each initial owner attains its own price bound with equality. Then fewer than $E$ further copies of $b$ can be inserted while retaining EFX. Here each slot keeps its actual physical upper goods.

Use the directed graph in which an agent points to a bundle if they strictly prefer it to their own and value all its physical goods at least one. Rotate cycles, or add $b$ to any bundle when this preserves EFX. Both operations preserve utilities and the slot structure. If stuck, every source (a bundle receiving no arrow) has a blocking observer who sees some good strictly below one there. If all upper goods are physically present, they are worth at least one, so this must be $c$. Equivalently, for the abstract numerical claim test only ordinary deletions and restrict arrows only by the ordinary goods present, with exactly the same conclusion. If $q_X$ copies have been appended, the observer's objection to deleting $c$ from $X+b$ implies
$$
1+q_X+e_X>E
$$
by the price bound and the original utility guarantee at level $t$.

For a source $Y$ minimizing $e_Y$, the other appended counts sum to at least $e_Y$ by Song's Lemma 4.4. In detail, for $0<\theta\le e_Y$, the bundles with $e_X\ge\theta$ contain all sources but omit a bundle of level zero. Some base owner from this set either holds or points to a bundle $Z$ outside it, since otherwise the incoming arrows to the outside would give a cycle there. This owner strictly prefers the current $Z$ to their own base bundle, because they acquired it by a strict improvement or currently point to it. The price bound for that owner gives $q_Z>e_X-e_Z\ge\theta-e_Z$, since $\lambda_i\ge1$. Thus intervals $[e_Z,e_Z+q_Z]$ for $Z\ne Y$ cover $(0,e_Y]$. Counting the one still unused copy would give more than $E$ copies, a contradiction.

This proof works for the numerical claim with signed bonuses and no assumptions on fictitious token values. In that formulation, throughout the process arrows test only ordinary items and an ordinary-item deletion is the only possible obstruction.

## Resolving the two events

**One buyer changes side.** Song's Proposition 5.1 applies with only ordinary deletions and the insertion bound just proved. For clarity, remove the indifferent buyer $j$ with starting time $s$. Run all other purchases in order, writing $f,w$ for the remaining ordinary counts. Stop at the last state with
$$
f+Ew\ge t-s.
$$
While this holds no purchase would exceed the stock. For instance, if $f=0$ and a $b$ purchase were due, the remaining $w$ copies of $c$ suffice for the purchases of $j$ strictly before $t$ in world 1. Hence $\tau_c(N_c+1)\ge t\ge\tau_b(N_b)$ in that world, contradicting (P). The other side uses (Q).

At equality, or if the next purchase ending this condition is of $b$, give $j$ all the remaining goods. Its price after any ordinary deletion is at most $t$. Otherwise a $c$ purchase is due with $w\ge1$ and $f+E(w-1)<t-s$. Give $j$ the $w$ copies and $q=\max(0,\lceil t-s-Ew\rceil)$ copies of $b$. The price is at least $t$. If $q>0$ every ordinary deletion leaves price at most $t$, and if $q=0$ the inequality for $w-1$ gives the same conclusion. The pending $c$ purchase supplies a bundle priced exactly $t$. Since $f-q<E$, use the insertion bound.

**Exchange with $D\le E$.** Put $t=\tau_c^{(1)}(N_c+1)$, where the superscript specifies the world. It is finite by (P). At least $N_c+1$ purchases of $c$ are due through $t$ in world 1. Only one $c$ buyer's list changes, and its delay $D\le E$ costs at most one purchase. Hence $\tau_c^{(2)}(N_c)\le t$. By (Q) at least $N_b+1$ purchases of $b$ in world 2 are due **strictly before** $t$.

Use a state of world 1 at $t$ with exactly $N_c$ purchases of $c$, leaving a $c$ purchase due there. Make all $b$ purchases through $t$. There are fewer than $N_b$ by (P). Only one $b$ buyer's list is delayed in world 1 relative to world 2, costing at most $\lceil D\rceil$ purchases through $t$. The remaining count of $b$ is therefore at most $\lceil D\rceil-1<E$. The insertion bound completes this case.

**Exchange with $D>E$.** Use Song's Proposition 8.6 for the auxiliary positive token values above. This is the exchange construction itself, not the general three-type theorem. The hypotheses here are the exchange worlds, genericity and $D>E>1$. The numerical scarcity assumption used to locate those worlds in Song's Section 6 is unnecessary once they have been located. Two details of the construction are important.

* No bundle ever has two tokens. In Section 8.3 the token positions and the other positions start with at most one each. The windows transfer whole bundles, and all subsequent insertions are ordinary goods. In the last case, the worlds of Sections 9.2–9.4 retain the holders of world 2. Lemma 9.2 and the other completions also insert only ordinary goods or transfer whole bundles.
* No agent whose bonus was replaced by a tiny number ends with a token. These agents are never initial holders. In the windows and pool steps the already assigned bundle transferred to a displaced agent goes to one of the two exchanging agents, both with positive true bonuses. Recipients from the pool get ordinary goods alone. Other changes of token ownership occur by Section 4's restricted envy cycles, where an agent must value **every** item of the bundle at least as highly as the ordinary good being inserted. The tiny token is strictly below both ordinary values for these observers. Thus it cannot be acquired this way.

Consequently reverting to the signed bonuses does not lower any observer's own value, and can only reduce the value of other bundles to them. All comparisons after ordinary deletions still hold. This finishes the numerical claim and hence the theorem. $\square$

This result leaves open unrestricted four-type instances. In particular three or more distinct upper-slot compositions can create assignment changes involving more than two starting prices.

## Finite check

Run `python3 efx/general/levels.py` from the research directory. With its fixed seed this tests 929 small-price exchanges using rational arithmetic, checking the two opposite stock inequalities and every final ordinary deletion. Of these, 633 have some negative bonus and 420 leave at least two ordinary goods for insertion. The script places 1,734 leftover goods. In these tests the direct insertion search sufficed without rotations. The check does not test the connectedness argument or the large-price exchange.

## Upper supplies beyond one layer

There is a useful asymmetric strengthening. Fix a partition into $k$ slots of composition $A$ and $l=n-k$ of composition $B$, both counts positive. Let at least $k$ agents weakly prefer $A$ to $B$ as whole slots. For each observer $i$ define
$$
L_i=N_b v_i(b)+N_c v_i(c),\qquad M_i=\max(v_i(b),v_i(c)),\qquad
R_i=\max\left(0,\frac{L_i-(l-1)M_i}{l}\right).
$$
It suffices that every one-item deletion from slot $A$ is worth at most $v_i(B)+R_i$ to observer $i$. There is **no** condition on remainders from $B$.

Indeed in this orientation every agent's utility in the numerical construction is nonnegative, so every final own value is at least the value of the reference slot $B$. In the regular states and small-exchange bases this follows from $t\ge0$, $u_i\ge0$ and the price bound attained by each owner. Insertions do not decrease utility. For the large exchange it follows from the positive auxiliary instance and the exclusion of tiny-bonus agents from token ownership. Tie perturbations can keep the required $k$ comparisons positive and pass the weak baseline bound to the limit. The numerical result for zero stocks can also be obtained directly by assigning the $k$ tokens to agents with nonnegative bonuses and then inserting the one ordinary type at sources. Such insertions test only ordinary deletions and each cycle rotation improves utility.

Thus $B$ deletions are covered. If some slot $A$ gets any ordinary good, deleting such a good gives a comparison that covers the entire upper slot $A$ for everyone. Otherwise all ordinary goods are in the $l$ slots of composition $B$. An observer holding an $A$ slot already covers every remainder of $A$. For an observer holding a $B$ slot, let $z$ be their own ordinary value. Each of the other $l-1$ ordinary packets is worth at most $z+M_i$ to them by the ordinary deletion inequalities. Hence $L_i\le lz+(l-1)M_i$, or $z\ge R_i$. This proves the claimed sufficient test.

Examples with original upper types $P,Q$ include the following.

* Take $k$ single copies of $P$ and $(n-k)q$ copies of $Q$. Whenever at least $k$ agents value $P$ at least as highly as $q$ copies of $Q$, choose $A=P$, $B=Q^q$. All lower stocks are allowed.
* If the total number of upper goods is a multiple of $n$ and each agent's upper values differ by at most a factor of two, every lower supply works. Make equal-size slots, splitting the $P$ counts as evenly as possible. There are at most two compositions, differing by replacing one upper item with another. Every deletion is covered by both compositions, since the replacement gap is at most the observer's least upper value.
* For **any** two upper supplies $a,b'$ with $n\ge2$, put $B=P^{\lfloor a/n\rfloor}Q^{\lfloor b'/n\rfloor}$ and put the two remainders on top of one more such slot to form $A$. Here $k=1$ and the test holds for all sufficiently large ordinary supplies when ordinary values are positive. The gap to cover depends only on the two remainders, independently of the size of the common upper part. More generally one may use the same construction for arbitrarily many upper types, splitting their counts modulo $n$.
