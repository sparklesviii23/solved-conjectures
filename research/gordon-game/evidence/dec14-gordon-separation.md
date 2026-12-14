# Gordon game: simultaneous separation of the residual boards

For Isbell's game on a prime cyclic group, this is a reachability statement against **arbitrary** responses, not a resolution of the winner. It rules out maintaining near-congruence of the two residual sets by continually changing the affine identification.

Use the field of order p, p an odd prime. Let T be the used increments with zero included, V the negatives of visited positions with zero included, s the current negative position, D and E their respective complements. White chooses y∈E with d=s−y∈D. The turn deletes d from D and y from E, with new current y. Black analogously chooses b, v=y−b. Let

    m=ceil(sqrt(p)),   r=ceil(p^(1/16)),   N=4 m r²,   L=2N.

**Theorem.** If r≥64, White has a deterministic strategy such that after L Black moves

    |D ∖ (cE+β)| ≥ (1−3/r) sqrt(p)

simultaneously for every c≠0 and β. In particular the lower bound is (1−o(1))sqrt(p) after O(p^(5/8)) rounds. The same asymptotic result can be enforced by Black, starting the rounds just after White's first move. The two families of permitted actions (choice of increment or of next negative position) are equivalent.

## 1. Local imbalance

Fix g(y)=cy+β. Write A=D∖g(E), B=g(E)∖D, M=D∩g(E), a=|A|=|B|. The value of a changes by at most one per individual move. When d and g(y) are distinct elements of M, White increases a by one. Black can reverse that increase only by using both new discrepancy sets, i.e.

    b∈A∪{g(y)},      g(v)∈B∪{d}.

Before a White turn, call it singular for g if either c=−1, s=β or 1+c−c²=0, s=(1−c)β. These alternatives on c are disjoint and there is at most one singular turn, since the negative positions never repeat.

Call the choice y harmful for g if any of the following holds:
* d∈A or g(y)∈B;
* d=g(y) and the turn is not singular;
* c=−1 and either β+d∉E or β+d=y.

Write H for its indicator. There are at most 3t+2 harmful choices, where t=|T|=|V|: a≤t, and the nonconstant linear equations in the remaining exclusions have at most one solution each. For any nonharmful, nonsingular turn the net change of a in the round is nonnegative, regardless of the reply.

Set K=floor((1−2/r)m). A White choice is called good for g automatically when a≥K or the turn is singular. Otherwise require it not harmful, and discard any choice allowing one of the following four types of reversal except the explicitly noted special cases. The bounds on the number of discarded choices use v=y−b.

1. b∈A, g(v)∈B: then y=b+g⁻¹(g(v)); at most a² choices.
2. b=g(y), g(v)=d: then (1+c−c²)y=s−(1−c)β; at most one choice by nonsingularity.
3. b=g(y), g(v)∈B: then g(v)=(1−c)g(y); at most a choices unless c=1. For c=1 allow the reversal; it uses v=−β and hence can occur only once.
4. b∈A, g(v)=d: then (1+c)y=s−β+cb; at most a choices unless c=−1. For c=−1 allow the reversal; it requires b=s−β. It cannot occur on two successive good rounds below K with neither singular. Indeed the new current v=β−d requires the next such reply b′=−d. But g⁻¹(−d)=β+d was in E and unequal to y by nonharmfulness; it is also unequal to v as d≠0, so is still in the next E. Thus −d does not lie in the next A. The alternative in which b′ is the newly introduced g(y′) is already accounted for by case 2.

Consequently in a block of two consecutive good rounds below K the net change is at least one, excluding blocks with a singular turn or the unique exceptional use at c=1.

## 2. Uniform estimates

Through L rounds, also allowing a single preceding opening move, t≤17 m r². Since m≥(r−1)^8≥r^8/2 and m/p≤2/m≤4/r^8, one has t/p≤68/r^6. The number of legal choices at each turn is at least p−2t>0, and no player can be terminal in this range. For a uniform legal White choice, with arbitrary prior history, the estimates are

    mean(H) ≤ (3t+2)/(p−2t) ≤ 300/r^6,
    mean(U) ≥ 1−(K²+2K+1+3t+2)/(p−2t) ≥ 2/r =: q,

where U denotes the good indicator. For the last inequality use m²≤p+2m, K²≤(1−2/r)²m² and r≥64.

## 3. Simultaneous deterministic choices

For each g keep two rational accounts, starting at 1. Multiply the first account in each White turn by

    (1+H)/(1+300/r^6).

Divide the rounds into consecutive disjoint blocks of two. With U₁,U₂ denoting the respective indicators of good choices, multiply the second account on the first and second White turn respectively by

    (1−qU₁/2)/(1−q²/2),       (1−U₁U₂/2)/(1−qU₁/2).

Each multiplier has conditional mean at most one over the current legal choices. This remains valid after any intervening Black reply. Choose a legal White move minimizing the new sum of all accounts; each quantity used is known before the reply. The sum starts below 2p² and cannot increase.

For each g the harmful count F is less than m/(8r). Otherwise the first log account is at least

    (log 2)m/(8r) − 2400m/r⁴ > m/(20r) > log(2p²).

Here and below log is natural; the last comparisons use m≥r^8/2, p≤r^16, r≥64. Likewise each g has more than 3m blocks with both rounds good, since otherwise the second log account is at least

    Nq²/2 − 3m log 2 = (8−3 log 2)m > log(2p²).

For a fixed g, if a ever reaches K on a round boundary, it can subsequently drop by at most 2F+1 in total, giving the claimed final bound. Otherwise all the successful blocks except at most two yield a net increase of at least one. In the remaining rounds the possible total decrease is at most 2F+1. This gives a final value greater than K, a contradiction. This proves the simultaneous assertion.

The result concerns arbitrary changing affine identifications of the residual sets, not all possible response strategies. In particular a large discrepancy by itself gives no Gordon win. No priority claim.
