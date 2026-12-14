# Two sites supplied only with widths at least two

Lane 04. Private proof candidate, 14 December 2026. No priority claim. Builds on 04_tworoot for the score corrections and parity argument. It uses 04_positiveprefix (including that note's finite-language verifier), **not** any assumed solution of the full tree or lobster conjecture.

**Theorem.** Take any tree T on n≥2 vertices and any two distinct vertices P,Q. At P and Q attach p and q genuine heads respectively, each with an arbitrary number of leaf children **at least two**. Attach arbitrarily many additional direct leaves at any of the n old vertices. If
    min(p,q) ≥ 4096(n+12),
the resulting tree is graceful. No restrictions on the distance, the balance of counts, any upper degrees or a previous labeling of T. Additional heads not meeting this width threshold may already be part of T, their children treated as direct leaves.

The main changes from 04_tworoot are to put the original neighbor on the *other* side of the bent anchor, and to use a long erasure permutation in place of a local five-entry adjustment. The erasure uses each designated parent at most once. This leaves an arbitrary positive prefix of quotas and sparse defects thereafter.

## 1. The signed offset repair

Call the anchor with more designated heads P, so p≥q. The core includes all vertices of T and all designated heads. At some heads promote one child each to the core. Write a,b for final counts of colors A,B, K=a+b, and w_v for each remaining fresh leaf demand, F=Σw_v, as in 04_tworoot. The total order is K+F.

Use d=0 for odd P-to-Q distance, and d=24 otherwise. Color P in A and Q in B. All core edges cross except when d=24, in which case the first edge PR on the P-to-Q path and 23 P-head edges have both endpoints in A. No such head has a promotion. Define signed offsets U=rank−d for A and −V=rank−(b−1) for B, with ranks starting at zero. Put P,Q at their respective zero offsets. When d=24 put R at U=+24 and the same-side P-heads at U=−1,…,−23. These supply exactly the same-side differences 1,…,d.

As in 04_tworoot §1, the remaining crossing scores (sums of signed offsets) must be the signed offsets of all vertices except Q, with one copy of each overlap value −d,…,−1 removed. This is equivalent to crossing rank sums d,…,K−2. Ordinary heads pay their own signed offsets. In the bent case the 23 same-side heads cancel −1,…,−23. The offset −24 will be handled differently.

Place every other old A or B vertex at a positive U or V equal to 64j, 1≤j≤3n. Keep all offsets distinct per color and all crossing scores of old edges distinct. This works by placing the remaining path vertices in order and then the branches going outwards: each new vertex has at most two placed neighbors with distinct offsets, so previous scores and occupied positions forbid fewer than 3n choices. Among the preplaced vertices at most one edge is crossing. Let O be all old offsets except Q, **including R when present**. Let C be the old crossing scores, **plus the artificial score −24 in the bent case**. No true score is −24 in that case: either it is a multiple of 64 or it is 24 minus a multiple of 64. Nor does −24 occur in O. Thus C and O are sets of size n−1, with 0 in O. All magnitudes in either are ≤192n.

For each pair c in C∖O and o in O∖C under any bijection, make two promotions, using Y a multiple of four in (400n,424n]. As before:

* For c>0 use an A child at U=c of a P-head at V=Y+c, and a B child at V=Y of a Q-head at U=Y+o. Scores −Y and o.
* For c<0 use a B child at V=−c of a Q-head at U=Y−c, and an A child at U=Y of a P-head at V=Y−o. Scores Y and o.

All these donors are distinct. The slot with signed offset c is unused in its color. Each other named magnitude in this correction lies above 192n and at most 616n. Each earlier pair excludes at most six choices of Y, out of 6n, since there are three large positions per pair, never more than two in a color. The large slots in a single color within the pair are separated by |c|≥4. All earlier positions here are multiples of four, except the explicitly unmarked 23 same-side heads.

For a genuine surplus c, that score covers the promoted child at c; the two new scores restore o and cover the other child. The artificial c=−24, if present, is necessarily used, and its child at V=24 needs **no** score because its occupancy cancels the final overlap −24. Thus this artificial instruction consumes no actual difference. The A position U=−24 is an ordinary Q-head, paying its own score. The two promotions and the accounting are valid also at P-to-Q distance two. No marked A position has 0<U<24, since the positive scores are at least 24.

## 2. Controlling the cut with the same tests

Take the color sizes a₀,b₀ after these corrections, before additional packets. Then δ=b₀−a₀≥−n−44: the original difference is at worst −(n−2), the miscolored heads cost 46 and each correction adds one on each side. Let h=56 and take H the least integer satisfying
    H≥168,   2H≥δ+2,   H+d≡0 (mod h).
Put T₀=H+d. All trials use this very same cut.

A packet adds three core children and uses three existing heads. In the version with two A children, set positive magnitudes U=u₁=p₁−v, U=u₂=p₁+p₂−v, V=v for the children. Their respective parents are P-heads at V=p₁,p₂ and a Q-head at U=p₁+p₂. The scores are −v,u₁,u₂, a permutation of the promoted offsets. In the reflected version interchange A and B magnitudes and negate signed scores.

For every r,s∈{0,1} insert r packets with two A children each and
    g=2H−δ+r−s
reflected packets. Thus a=a₀+g+2r, b=b₀+2g+r, b−a=2H−s. The total J=g+r satisfies g≥1 and J≤n+492. In fact H≤223 if the initial lower bound 168 dominates; otherwise H≤ceil((δ+2)/2)+55. Put M=640n+8J. For 1≤j≤J set
    u= M+8j,            v₀=M+8(J+j),
    p₁=u+v₀,            p₂=2M+8(3J+j).
Take v=v₀, but allow v=v₀+1 independently in one packet of either direction. All six unperturbed ranges in increasing order are u,v₀,p₁,p₂,u₂,p₁+p₂, where
    u₂=3M+8(3J+2j),     p₁+p₂=4M+8(4J+3j).
Since M≥8J, they are separated by at least eight, also within each range, and a unit perturbation keeps spacing ≥4. The largest offset magnitude is bounded by
    W=2648n+43296
because 4M+56J=2560n+88J. Mark the old vertices, donors and core children, but no other positions. Marks have spacing ≥4 per color, and the only marked A offset below 24 is P at zero. Both color sizes are ≥4096(n+12)−23, so all positions fit. The remaining slots take all ordinary heads of the opposite site. There are long consecutive unmarked runs at the far end of A and at the beginning of B.

## 3. The prefix in ordinary lengths

Fold the first H ranks of B in reverse before A into a low column. The rest of B is the high column. Low is longer than high by s. Give low rank u label −u, high rank u label F+1+u, and allocate 1,…,F to fresh leaves. All B positions through 2H+d+23 are unmarked P-heads: b−2H=a−s>W+d+24. The H folded P-head edges give lengths d+1,…,d+H. With the same-side edges and the remaining crossings this gives core lengths exactly
    1,…,T₀  and  F+T₀+1,…,F+K−1.
The low rank T₀ is P; every lower position in its column is unmarked. Its next 23 positions are unmarked Q-heads. There is no exception at R: it has low rank T₀+24. The final low rank Y is an unspent Q-head. Try the untrimmed tree and the tree with one child of Y removed, recomputing F. On success after trimming, add that leaf one above the opposite extreme to realize the last length. In either version F>K+48≥2T₀, since at most 2(n−1)+3(n+492) leaves were promoted, p,q≥4096(n+12) and every head had at least two children.

## 4. An erasure with no repeated parent

For t=0,…,T₀−1 use one label F−t at low and one label 1+t at high. In either case assigning rank u pays length F+T₀−f with f=t+T₀−u. We need all f in [0,2T₀) once. Set D=f−t, so u=T₀−D.

First produce two assignments at each t, using all f, without yet choosing the column. Use h=56 and the following permutation w of 0,…,55:
    4,11,18,25,1,2,6,0,3,7,5,10,8,21,9,13,23,24,12,15,14,17,16,19,26,20,34,22,
    36,37,27,28,29,30,31,32,33,45,35,47,38,39,40,41,42,43,44,54,46,49,48,51,50,53,52,55.
Direct integer comparison gives
    {2i−w_i:0≤i<h} = {−19,−14,−9,−4} ∪ [5,h].
For each i use the two pairs (t,f)=(w_i,2i),(w_i+1,2i+1). This spends all f below 2h, supplies each listed D twice, and uses each t from 0 through h twice except the endpoints once.

Write N=T₀, a multiple of h at least 3h. Complete the pairs as follows:
* At nonmultiples t>h use f=2t and 2t+1.
* At multiples t=0,h,…,N−2h use f=2(t+h).
* At multiples t=2h,…,N−h use f=2(t−h)+1.
* At t=N−h also use f=2t+1.

Each t is now used twice. The added even f have halves h,…,N−1 exactly, and so do the added odd f after subtracting one. Their D sets are, respectively, h+1,…,N exactly and the same interval with N−2h+1 replaced by 1. Thus each D in
    {−19,−14,−9,−4} ∪ [5,N]
occurs twice, except N−2h+1 once; D=1 occurs once.

Form the bipartite graph of the pairs, joining each t to its D. Every degree is at most two, so paths and even cycles can be edge-colored alternately low and high. Choose the component direction to put the unique D=1 on high. This gives one of each column at every t and no rank u used twice in either column. Only the charges at D=−19,−14,−9,−4 extend beyond the prefix, all within the verified clear band. Thus every charge is at an unmarked genuine head, leaving quota ≥1.

## 5. Why the leaf theorem applies

The remaining labels and lengths are the identical interval [T₀+1,F−T₀]. Translate both to start at zero. With its size L, the maps are F_{2u}(x)=x+u and F_{2u−1}(x)=L−1−x+u. Reversing inputs exchanges columns. Interleave the two column lists ending in Y, the last low vertex; this is possible since low is longer by zero or one. Increase every owner index by one and add a single extra request at index zero. Now the output zero forces owner and input zero; deleting that pair and reflecting inputs, after lowering the output by one, recovers the original maps as in 04_tworoot §6.

The interleaved quotas satisfy 04_positiveprefix:
* The ranks u<T₀−4 in both columns are positive. No original mark occurs there and each was charged at most once.
* The next three ranks of both columns are uncharged unmarked heads, giving six rich entries.
* In the tail starting at u=T₀−1 the only possible nonrich entries besides marks and the final trim are the high rank T₀−1 and the four charges in each column at T₀+4,+9,+14,+19. Their distance to one another and to the nearest marks in that column is at least four. On low the nearby marks are P at T₀ and possibly R at T₀+24; on high there are none nearby. The last Y is positive, the third-last is rich and the fourth-last positive because the preceding low and high positions are unspent heads. Marks have spacing four throughout either column. The tail is far longer than four.

By 04_positiveprefix the sole condition is that output minus input summed over every assignment be even. The initial forced pair, erasures and reflections do not change that condition. Write π for original ranks, V_B for total B weight and V for total high weight. As in 04_tworoot §6, on the whole fresh assignment the condition is
    Σ π(v) w_v + V_B + F(V+T₀−H) = 0 mod 2.
Indeed low fresh edges contribute their folded rank u to length minus label modulo two, high contribute u+F+1, and the required fresh lengths exceed the fresh labels in total by FT₀. The rank change contributes FH plus the weight folded out of B. If neither full nor trimmed version succeeds, subtracting the tests gives V+T₀−H=a−1. Hence necessarily
    Q*= Σ π(v)w_v + V_B + F(a−1) = 1 mod 2.

## 6. Parity contradiction

As in 04_tworoot §7, failure on all trials implies a common original width parity per family: permute any two heads to consecutive ordinary positions and compare their swap. With r=1 both packet directions exist. Changing v in one unreflected packet moves two promoted A positions and one promoted B position by one. The donors stay fixed; the resulting change in Q* is the common P-head parity. This must be zero. The reflected packet gives zero Q-head parity.

The faults, vertices where w_v differs from 1+deg_core(v) modulo two, now form a fixed subset of T. No head is a fault, and adding a promotion changes neither the status of its parent nor the fault set. Let f_B be the parity of the number of faults in B and t₀ the parity of the total (=K+F mod 2). For the nominal weights 1+deg_core the rank sum is
    binom(a,2)+binom(b,2)+binom(K−1,2)
modulo two; as d is even the replacement of the first d crossing sums by lengths 1,…,d does not affect this calculation. The nominal B weight is b+K−1−d. Since all old A ranks are even and all old B ranks have parity b−1, substitution gives
    Q*= b f_B + t₀(a−1).
Here b=b₀+2g+r and a=a₀+g+2r. At fixed r varying s changes only a parity, forcing t₀=0. Then varying r changes b parity and forces f_B=0. This contradicts Q*=1, proving the theorem after translation of the label interval.

## 7. Replay scope

Run 04_two2.py with Python 3.10+ and assertions enabled. It checks the 56-term identity, alternating assignments, all core lengths, both erasures and hypotheses for the positive-prefix test, and the parity comparisons for 48 groups, 288 boards, 49,365,504 core-edge checks and 2,045,568 erased positions. The examples check implementation and arithmetic; the proof for unrestricted sizes is the argument above and the separate matching-language verification.
