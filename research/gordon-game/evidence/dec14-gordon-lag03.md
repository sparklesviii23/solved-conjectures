# Gordon game: lagged cancellation, its true half-board horizon, and the interval-hitting issue

Research note. This does **not** prove Isbell's conjecture. It is (i) a full strategy on an explicit family of reachable boards, including a linear number of remaining choices, (ii) an asymptotically sharp universal obstruction to applying this *specific* strategy too early, and (iii) a proof that a literal interval board of this form is not forceable against arbitrary earlier play.

Use ordinary positions. Initially the current position is zero. Increments are distinct nonzero residues mod p. No position may repeat. A player unable to move loses. On a supplied board, D denotes unused colors, Y unvisited ordinary positions, x the current position. Their cardinalities |D|=|Y|=r. The next two sections use a **fixed lag** policy for the second player on this board: for some preselected nonzero e₀, respond to the first player's i-th increment eᵢ by −eᵢ₋₁, for every i. This does not mean responding by −eᵢ (which would always be illegal).

## 1. A long authentic endgame

Let p=2n+1 be odd (not necessarily prime), k≥2, k+1≤n≤2k. Starting at 0, traverse [0,k−1] in Walecki order 0,k−1,1,k−2,…, then jump +k and traverse the reverse order translated by k. The 2k−1 moves of this specified prefix end at k and spend ±1,…,±(k−1), k; the visited positions are exactly [0,2k−1].

**Claim.** Black can now win against every continuation by White. In fact, every d in [k+1,n] wins as the next Black move. For d<2k use fixed lag with e₀=k after that move. For d=2k one exceptional response suffices.

Set X=[k+1,n]∖{d}. The remaining colors after d are X and −[k,n]. The unvisited positions, relative to d, are
\[
U=Y-d=[2k-d,p-1-d]\setminus\{k\}.
\]
First take d<2k. Then X⊆U, 0∉U. Inductively White starts turn i at d+eᵢ₋₁, and all previous White increments in this continuation are in X. If White could now use −v, v∈[k,n], then eᵢ₋₁−v would have to lie in U. A negative integer difference is impossible since it is ≥k−n≥−k and U stops below p−k. For the first turn a nonnegative difference is at most 0. Later v≥k+1 since −k was spent. The previous White landing required eᵢ₋₂+eᵢ₋₁∈U (no wrap as both ≤n), so
\[
e_{i-1}-v\le p-1-d-k-(k+1) \le 2k-d-1.
\]
Consequently White can only use an increment eᵢ∈X. Black's proposed response −eᵢ₋₁ is unused: the e-jumps are distinct, no eᵢ equals k and the positive and negative intervals are disjoint. It lands at d+eᵢ, initially available and distinct from earlier Black landings. All White landings relative to d are sums eⱼ₋₁+eⱼ≥2k+1>n without wrap, so none interferes. This proves the induction and the win by finiteness.

If d=2k, then n=2k and U=[0,2k]∖{k}. The only White move is −k, to relative position 0. Black takes k+1, landing at relative position k+1. A remaining positive increment lands above 2k without wrap, and a remaining negative increment lands at a nonpositive relative integer, with zero used and all negative residues larger than 2k. This is a win as well. This correction was pointed out by lane 01.

For arbitrarily large primes set k=⌈(p−1)/4⌉ and d=k+1. At lag activation r=p−1−2k=p/2+O(1). White initially has exactly |{e∈X:e≤p−1−k−d}|=p/4+O(1) legal choices. There are also paths of linear length against the lag, since White may play the elements of any subset of X∩[1,⌊(p−1−d)/2⌋] in increasing order: the consecutive sums are then increasing, in U and above n. The separate advancing-sweep strategy in dec14-gordon-walecki01.md allows a shorter prescribed prefix for d=k+1. It is not fixed lag.

## 2. Why fixed lag cannot begin significantly earlier

Let p be an odd prime and let the board be arbitrary. Write L=2r−p. If
\[
                        L\ge 10 p^{2/3},
\]
then no fixed lag wins. Against any e₀, the first mover on this board can force the proposed policy to fail by their \(\lceil2p/L\rceil+2\)-nd turn. Failure means that a prescribed lag move is illegal; an unrestricted move might well be available instead. In particular, in a linear-density initial portion strictly above half, any supposed lag strategy allowing resets needs linearly many such deviations on some play (restart the test after each deviation).

We use the following truncated sum inequality. For nonempty A,B⊆F_p and 1≤t≤min(|A|,|B|), the number of representations r(z) as a+b satisfies
\[
             \sum_z\min(t,r(z))\ge t\min(p,|A|+|B|-t).
\]
Here is a proof for clarity. Induct on the smaller size b=|B|≤a=|A|; b=1 or a=p are immediate. After translation of B arrange 0<m=|A∩B|<b. Otherwise every translate meeting A lies entirely inside it, making A invariant under a nonzero difference of B, impossible. Put S=A∩B,R=A∪B,C=A∖B,E=B∖A. The representation counts for A+B are the sum of those for R+S and C+E (cross terms commute). For m≥t apply induction to R+S. For m<t count the full first part (pointwise ≤m) and the second truncated at t−m; induction gives at least
\[
m(a+b-m)+(t-m)(a+b-m-t)=t(a+b-t),
\]
as a+b−m=|R|≤p. This proves the inequality.

To analyze the policy let c=x−e₀ and U=Y−c. On a successful line the first mover's successive landings relative to c are eᵢ₋₁+eᵢ, and the second mover's are eᵢ. Assume all prescribed responses work through the claimed horizon. We arrange a first round e₁ and a **poisoned** color b∈D, b∉{±e₀,±e₁}, so that b cannot subsequently be a legal landing relative to c. Initially at least L choices are available for e₁. If |D∖U|≥5 choose b there off ±e₀, then take e₁ avoiding ±e₀,±b. Otherwise |U∖D|≤4 and we can take b=e₀+e₁∈D avoiding the indicated exceptions: omit ≤4 choices whose sum is outside D and the bounded set for e₁=±e₀, e₀+e₁=±e₀ or e₀+e₁=±e₁. In this case b has already been occupied as the first mover's initial landing. This fixes a common first round in both cases.

For j≥1 let Rⱼ consist of endpoints eⱼ of j successful rounds extending this first round, avoiding ±b among their e's, and with eⱼ+b different from every occupied relative landing of the j rounds (it need not lie in U yet). Thus e₁∈R₁. For each v∈Rⱼ, fix one witnessing path. Every prospective next e=w∈D with v+w∈U gives a member w of Rⱼ₊₁ except at most 6j+2 choices per v: exclude the 2j spent colors, ±b, and choices making either v+w or b+w equal to one of the 2j occupied landings. The first mover's step is then legal; the response is legal by hypothesis. Also w+b is neither w nor v+w as b≠0 and v≠b.

Take \(t=\min(|R_j|,\lfloor L/4\rfloor)\). Apply the truncated inequality to U−Rⱼ. The normalized total (divide by t) is ≥min(p,r+|Rⱼ|−t); at most p−r of this can occur outside D. On D∖Rⱼ₊₁ all representations are among the exclusions. Hence
\[
 |R_{j+1}|\ge \min(r,L+|R_j|-t) -(6j+2)|R_j|/t .
\]
For j≤⌈2p/L⌉, the error is ≤100p²/L²≤L/4: indeed |Rⱼ|/t≤5p/L and 6j+2≤20p/L. Thus each step increases the size by at least L/2 or attains size ≥r−L/4. By j≤⌈2p/L⌉+1 we reach an endpoint v in D∩(U−b), since the latter set has size ≥L. Now the first mover plays b legally: ±b were avoided, the offset v+b is in U, and the chosen path avoided that landing. But the proposed response to b would land at relative b itself, impossible. This is the contradiction.

## 3. Exact interval boards cannot be forced

In fact either player can prevent every such large complete interval, even allowing shifts and changes of generator. For any fixed ε>0 and all sufficiently large primes the preventing player can, in Oε(log p) of their own turns, hit every length-⌈εp⌉ arithmetic progression with nonzero step, both among spent colors and among visited positions. Pick each legal move uniformly. At any of these early turns only Oε(log p) choices of a color or a landing are excluded; the conditional probability of hitting a specified progression in the relevant coordinate is ≥ε/2. A union bound over at most 2p² tests gives positive success probability against any adaptive opponent after ⌈8 log(p)/ε⌉ turns. Finite perfect-information determinacy then gives a deterministic strategy for that finite goal. Once hit, a progression cannot reappear as a wholly unused interval.

The same argument with ⌊εp/16⌋ turns gives Ωε(p) hits on each such progression, simultaneously: the conditional lower bound persists, and binomial lower-tail bounds apply by conditioning or coupling. These bounds rule out forcing a complete or near-complete interval of that scale at the required later depth. They do not rule out a perforated configuration where a different response tolerates the missing labels, nor do they assert anything about the unrestricted opening winner.

## 4. Replay

The companion dec14-gordon-lag03.py generates the intervals, directly recurses every White choice in small cases, and checks the one exceptional correction. Run with ordinary Python and assertions enabled. The analytic proof covers all sizes.

Replay output (ordinary boards, small calls, small arcs, increasing-trace steps, corrections): `families 171600 1694 1419 1033889 99`.
