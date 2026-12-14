# Long total spine with only a bounded number of marked sites

Internal Bermond proof candidate, 14 December 2026. No priority claim. Uses especially 02_many, 02_cut, 02_oneall and the two-family construction of 02_twoall. This is **not** a proof for arbitrary lobsters.

**Theorem.** For fixed m there is a finite G(m) such that the following lobster is graceful. Take a path of length at least G(m) with at most m marked vertices, including both endpoints. At each marked vertex put arbitrary many direct leaves and arbitrary many heads, each carrying arbitrary positive numbers of pendant children. All unmarked path vertices are bare.

There is no lower bound on individual gaps, no ratio condition, and no bound on multiplicities or widths. In particular, the path can be very long only in one location, with many consecutive marked vertices elsewhere. This is an eventual theorem: at bounded spine length some families with arbitrarily many heads or children may remain unresolved.

## 1. Reduction and the mixed-gap task

First prove the following lemma. Among m≥2 sites in path order, specify each gap as short (exactly one edge) or long. At least one is long. Put arbitrary direct, head and child counts at the sites. If two distinct sites each have at least
    H(m)=30,000,000(m+22)
heads, the resulting lobster is graceful whenever the long distances are all sufficiently large in terms of m alone.

This differs from 02_twoall by requiring **no freedom** to stretch short edges, including those on either side of either of the two designated sites. Select the two designated sites X,Y with X having at least as many direct leaves as Y. Other sites will be treated uniformly regardless of head counts. The plan is to prepare an ordinary seed for any prescribed residues of long distances modulo four, with a near-extreme same-end edge on each long gap, then apply 02_many. The seed need not be a subgraph of the final lobster.

Write J for the number of short gaps. Let A be the flag that X,Y are joined by a short edge, E the flag that there is an X–Z–Y path of two short edges. In case E=1 call Z special. All remaining sites other than X,Y will be called ordinary sites. Let x be the number of short edges from X to ordinary sites. Thus J−A−2E−x counts the short B–B edges below.

## 2. Coordinates, capacities, and the ordinary sites

Use exactly the two kinds of ranks from 02_twoall. Exterior A and B ranks run from 0 through L−1 and R−1 respectively. Add A depths 1,…,M and B depths 1,…,P=M+δ as negative ranks, where δ∈{1,2} chosen according to the parity of the total number of these ladder positions. For C leaf requests at the end the actual labels are
    A_i ↦ R+P+M+C+i,     B_j ↦ R−1−j,     leaf z ↦ R+P+C−1−z,    0≤z<C.
It suffices to attain all crossing scores i+j in [−P,L+R−2], same-kind lengths 1,…,M, and leaf lengths M+1,…,M+C. The default assignment of every ladder position to X=A₀ would give all negative scores via B slots and all same-kind lengths via A slots. We will reassign some positions and keep track of the resulting differences.

Put Y=B_V. Every ordinary site is B_v. When it has no direct leaves take v>0, otherwise take v<0 and treat the site itself as a B ladder position with its direct leaves as positive quota. Write h for the number of such negative ordinary sites. If Z is special put Z=A_z, taking z=1 when Z has no direct leaves, and z=−1 or −2 (either available) when Z has directs. In the latter case Z itself is an A ladder position with its required directs as quota. Write E₊,E₋ for these two cases (E₊+E₋=E).

Choose exterior direct-leaf counts d_X,d_Y as in 02_twoall but with threshold 1500(m+22). Namely if X has at least this many direct leaves take d_X,d_Y to be the parities of the two direct counts. Otherwise take all direct leaves at both. Let
    n=m+d_X+d_Y+20≤3001(m+22).
For a site with y heads let t=0 if y=0, t=1 if y is odd, t=2 if y is positive even. Use this t for all ordinary and special sites. Write T for the sum over ordinary sites only and t_Z=0 if Z absent.

On each long gap j let c_j=1 if incident with X and 0 otherwise. Use r_j=4+((g_j−c_j) mod 2) segments to achieve distance g_j, adding 600n to the first r_j. Write W=Σr_j. One long gap, say the first, will also contain one special even path called the packet between two consecutive segments.

At X choose P mode if at least three heads have width at least two, promoting one child each from p=1 or 2 such heads and taking s=0. Otherwise use S mode, moving s=1 or 2 singleton branches of X entirely onto the exterior (we may use s+2 instead), taking p=0. Choose the parity of s+p so
    W+J−E−A−E₋+s+p+d_Y−x+T ≡ y_Y    (mod 2).              (1)
This ensures an integral pairing at Y. Set
    V=W+J−E−h+d_X+d_Y+2s+p+t_Z,
so 599n≤V≤606n. The total number of ladder positions is the total number of genuine heads minus s plus h+E₋.

Give the ordinary sites distinct ranks with 20n≤|v|≤80n, so that the lengths of short edges joining two ordinary sites are distinct and at least 12, even if the magnitude of any negative-site rank changes by one. One may greedily choose the ranks in spine order: keep signed ranks at distance at least 15, and when the preceding site is ordinary and the gap short, keep the new length at distance at least five from all earlier such lengths. Each earlier rank excludes at most 29 choices and each earlier length at most 18. Under perturbation by one, a length changes by at most two. The nominal magnitudes can be kept one step inside the range.

A short X–B_v edge pays the score v. For v<0 and **no** such edge, restore the missing score v via a Y-head A_{−(V−v)}. For each of the t individual heads of B_v choose a private score σ∈[180n,220n], put
    b=V−σ−v,
use that head at B_{−b}, and restore its score −b via a Y-head A_{−(V+b)}. The ordinary-site head itself pays length V−σ. The σ and, separately, the b can be chosen at pairwise distances at least five, with room for one-step switches: use the interval greedily, each previous pair excluding at most 18 choices for the next nominal score. Then b>290n, b<510n. This treatment **also of the positive sites** is important: it trades no small A-depth for a positive-site head.

At X put the d_X exterior direct leaves on B₀,…,B_{d_X−1}; their ranks are scores. At Y put the d_Y exterior direct leaves at B ranks n,…,n+d_Y−1, paying the corresponding lengths V minus their ranks. In S mode for l=1,…,s use the actual branch X–B_i–B_j with
    i=120n+4l,     j=390n+8l,
each independently allowing +1 for l=1. Its score is i and its length is j−i. In P mode take X heads at B-depths 4 or 5 (both eligible), also 6 if a second promotion is needed, reserving all three for widths ≥2. Use the child at B-rank j=255n+8l, l=1,…,p, allowing +1 for l=1. It pays its parent's B-depth plus j.

## 3. Packet and special-site assignments

If Z is present, put its t_Z individual heads at A depths a chosen in order from
    a₁=5 or 6,     a₂=9.
They pay lengths a+z instead of a. The edge X–Z pays length |z|, and Z–Y pays score V+z. If A=1 the single edge X–Y instead pays score V.

The following table gives a path contained in the first **long** gap, unrelated to the positions of X,Y. In each row read alternating B,A,…,B; a displayed B integer b means B_{V+b}, whereas an A integer i means A_i. The free symbol a is a₁. Choose only the indicated row.
    
    A=1                   −2  1   1  2   2  3   3  4  −3
    A=0,E₊=0,t_Z=0        −1  1   1  2   2  3  −2
    E₋=1,t_Z=1           −a−1 1  −1  2   1  3   2  4  −2
    E₋=1,t_Z=2           −10  1  −1  3  −2  5   1  4   3  6  2  2  −a−2
    E₊=1,t_Z=0            −2  2   1  3  −1
    E₊=1,t_Z=1            −2  2   1  4   2  5  −1  3  −a−3
    E₊=1,t_Z=2           −11  2  −2  4  −1  5   1  6   2  3  −a−3

Use the least exterior ranges containing all these vertices, X and Y; thus the greatest A and B ranks give L−1,R−1. The packet together with X,Y and any positive Z uses all exterior A ranks and all B ranks at least V. It uses 2+t_Z B ranks below V, two of them its endpoints. By direct addition the packet and the short X–Y or Z–Y score, if applicable, give all scores from V through L+R−2, plus exactly these below V:
* V−1 if A=1;
* V+z if E₋=1;
* V−a_j for the t_Z individual heads.
All these extra scores are distinct. In particular no physical long gap is needed at either large site.

For **every remaining score** σ∈[0,V) not already paid (by this table, the positive X–B short edges, the X-directs or the first edges of S strips) put a Y-head at A depth V−σ. This exactly avoids the individual Z-head depths and the position of negative Z itself. The score and slot capacities for these steps do not intersect any other protected assignments.

If Z has 2l heads still to receive, use a B-depth interval I=[3V+10,3V+10+l) and set I′=I−z. Give Z the B-depths of I and A-depths V+I′. Give Y the B-depths in I′∖I and A-depths V+(I∖I′). For I∪I′ this preserves both the full negative scores and the full ordinary lengths of these A slots. Indeed Z heads contribute negative depths I′ and lengths V+I; the two sets assigned to Y give the complements. The cost in Y heads is 2b₀ with b₀=min(l,|z|); take l=b₀=0 when Z absent. No position here is required to have bounded depth independently of l, and these positions are never terminals of the long segments.

Counting Y heads before assigning its own pairs gives
    t_Y=V−A−E₋−t_Z−d_X−s−x₊+h−x₋+T+2b₀
       =W+J−E−A−E₋+s+p+d_Y−x+T+2b₀,
where x₊,x₋ split x by ordinary-site sign. This agrees with (1). For every remaining pair assigned to a site B_v (including Y), take consecutive B depths u starting at 5V+l in increasing order of v, and assign B_{−u}, A_{−(u+v)}. Both the negative scores and same-kind lengths are preserved. Both lists of depths increase strictly, all are beyond the earlier occupied positions, and their maxima are below 6V+l plus the number of such pairs. There is room: H(m)>12V+40 and t_Y≤610n. Indeed M≥(y_X−s−2)/2+l plus the number of remaining pairs. Assign every unused ladder position to X. Depths 1,3,4,5,6 and the last two of B are at X. The count is exactly right by the total size of the ladder.

## 4. Payment and supply of segments

Consider the lost A lengths. An A slot moved from X to Y in the default picture leaves its depth unpaid, before other edges are counted; pairs and the simultaneous I,I′ operation do not count as losses. The special t_Z individual heads likewise leave their own A depths unpaid and pay a+z. A negative Z pays its own depth by X–Z, so that position has no net effect. Thus the initial losses are t_Y−2b₀+t_Z.

The following payments use distinct ones of these losses:
* The t_Z payments a+z all correspond to included Y depths; if Z is positive, the X–Z length 1 does also. The listed a's differ by at least three and |z|≤2.
* Each short edge between ordinary sites pays a length in [12,160n], distinct from the preceding payments. Its corresponding score for Y is in [V−160n,V−12], all included in the allocation. A short Y–B_v edge pays V−v, included for positive v because this ordinary site cannot also neighbor X by a short edge, and restored for negative v for the same reason.
* The T ordinary-site individual heads pay their distinct lengths V−σ. The d_Y direct leaves of Y pay Y lengths corresponding to ranks in [n,n+d_Y). The S strips or P promotions pay lengths near 270n or 255n respectively, whose Y scores exceed 300n and are below V−160n. These ranges are separated from all other payments and the corresponding Y slots are present.

Thus the count of unpaid lengths is
    t_Y−2b₀+t_Z − (t_Z+E₊+J−A−2E−x+T+d_Y+s+p) = W.
Every such length is positive and ≤3V. For example, all the Y losses for scores in [90n,100n] remain available, hence there are at least m of either parity. The same computations verify that all crossing scores from −P through L+R−2 have been used once, and no other same-kind lengths overlap. The B ranks still unused below V number
    V−(m−2−E−h)−(2+t_Z)−(2s+p+d_X+d_Y)
      = W−(m−1−J)−1.
These are exactly the intermediate terminals needed to break the long gaps into r_j segments each, apart from the two endpoints of the packet which separate two segments of the first long gap. The packet may be placed immediately after its first segment. Only X can be an A terminal of one of the new segments. Every terminal rank is bounded in terms of m alone.

## 5. Widths, residue control, and lengthening

The scalar steps use exactly 02_twoall §§5–6. For clarity the rules and extra freedoms are given here. Ignore for now any residual even demands at X,Y. Each ladder position has positive quota: a head's residual child count or a negative site's direct count. With e the parity of their total, the scalar is the parity of the sum of the quotas times
    b−δ for B-depth b,      a−1+e for A-depth a.                (2)
The corresponding child rules are D_{b−δ}(z)=z+b−δ and R_a(z)=C−1−z+a. As in 02_twoall the ordinary nonnegative F word suffices for δ=1; for δ=2 sort the X widths at B-depths 1 and 3 so the count at F_{−2} does not exceed that at F₂. Then 04_even §2 gives sufficiency. These two slots never bear promotions.

* In P, varying the first promoted parent between depths 4 and 5 changes (2) by one and leaves all other assignments unaltered. Both are eligible before the promotion.
* In S, if X has mixed parities exchange representatives at its last two B slots. Use singletons for B depths 1,3 and for the strips, which still leaves representatives. If Y has mixed parities use consecutive B slots in its ordinary paired allocation. If X is homogeneous it is odd. In this case with Y homogeneous even, vary i of the first S strip by one. The one changed Y-score slot swaps with an X slot, changing (2) by one.
* Suppose both anchors have odd widths. If an ordinary site has an even-width head, put one at its first individual slot and vary σ by one. If a special site has an even-width head, put one at its first individual slot and switch a₁. Its packet may change, but the values of t_Z,s,p,V do not. In either case just one even head changes its depth parity. All other affected slots have odd quota.
* Now all heads are odd. If a negative ordinary site has even direct count, vary its depth by one. Similarly for a negative special site vary z between −1 and −2. The two resulting values of t_Y may differ by two but (1) is unchanged and there is room for both choices. The other even slots are fixed; hence this toggles (2).
* If every quota is odd, (2) is M(M+e)−[δ=2]. This vanishes automatically for δ=1, and for δ=2 choose s or s+2 at the outset to obtain M odd.

It follows that the provisional ladder can always be completed. Residual direct counts have rules R₀ and D_{−V−δ} at X,Y. If the latter is nonempty the former has at least 2(V+δ) available by the threshold choice in §2 since n≤m+22 then. Apply 02_spread §6 for the simultaneous even batches, then ordinary symmetric R₀ pairs.

Each segment is now supplied by the operation of 02_twoall §4. At current sizes L,R choose an unpaid length a>0. Between the two specified terminals with absolute ranks ν₁,ν₂ and c of them in A, add a path with a single A–A edge of that length and the rest crossing edges of all next scores. The path length l can be any sufficiently large number in the residue prescribed by
    l−1≡c (mod 2),   a≡ν₁+ν₂+(l−1−c)/2+c(L+R−1) (mod 2).
No old rank or score is changed. Along a long gap j only c_j segments have an A terminal; the intermediate junction ranks cancel in the sum of these equations. For the first long gap subtract the length of the packet from g_j and add the ranks of its two endpoints to the sum of the outer ranks. Thus each gap imposes a prescribed parity for the number of odd pending lengths, independent of all bare meeting positions. Its terms involving L+R−1 depend only on the segment order and original L,R, because each step changes this parity by c.

After (2) is settled, vary only j of the first S strip or of the first P promotion by one. This toggles the parity of the total pending odd lengths without changing the packet, the endpoint terms or the scalar. No conflicting assignments arise by the strict slack above. Thus the parity of that total can be made to agree with the sum of all prescribed parities. The gap-by-gap allocation then exists: give each long gap zero or one odd length as prescribed and add pairs up to the available capacity. The possible totals form a step-two interval with lower endpoint at most m and upper endpoint at least W−m; the count lies in this interval. This obtains a graceful seed with the desired distance residues.

For fixed m all exterior ranges used before applying the segment operation, terminal ranks, pending lengths and numbers of segments are bounded independently of widths and multiplicities. Using the first permitted sufficiently large segment width from 02_twoall §4 each time gives a bounded maximum for all resulting exterior ranges as well. Every long gap has a genuine A–A edge whose endpoints are within this bounded depth of the high end. Apply 02_many to lengthen one such edge per long gap by the independent additional multiples of four. This proves the mixed-gap lemma.

## 6. Deduction of the stated theorem

Suppose there are counterexamples with at most m marked sites and total length tending to infinity. After taking subsequences fix the number of sites; every individual gap is either constant or tends to infinity, and the same dichotomy applies to each site's head count. Replace each fixed gap by a fixed path of unit short edges, making each of its interior sites marked with no demands. The augmented number m′ of sites is fixed on this subsequence. At least one gap is long.

* If at least two head counts tend to infinity the mixed-gap lemma applies at m′.
* If exactly one head count tends to infinity, use 02_oneall §§1–3 directly with X this site and bounded B the sum of all other head counts. Compress long gaps alone to the least positive lengths of their residues. Short unit edges are untouched. The two-sided rooted caterpillar seed is still of order at most (4m′+B)². Only edges on long gaps need the final lengthening. Its required head count and depth bound are fixed on the subsequence. The elementary nonpolynomial option in that note suffices.
* If every head count is bounded, the skeleton of sites and heads has bounded order. The children at all heads and all direct leaves at the sites are exactly the arbitrary prescribed direct demands of 02_cut §8. Its simultaneous replacement corollary applies to the long gaps.

All alternatives contradict the counterexamples. The constants here were chosen only for existence. The argument does not resolve general short-spine instances at a given marked count.

## 7. Checks

The companion 02_marked.py is a standard-library Python 3.10+ replay. With assertions enabled, it verifies 155 profile choices over the adjacency, common-site and disjoint cases, including both scalar and final-link toggles where applicable. It checks the exact non-X slot inventory and the full crossing and same-kind payment sets relative to the default X assignment; 750,262 segment equations are checked in symbolic coordinates with exterior sizes reaching 30,453 bits. The optional --deep flag repeats the uncancelled quadratic rank-weight equality throughout, as in the original run; otherwise the large-number checks use its exactly equivalent linear reduction at fixed imbalance. The script also constructs 165 small examples across all seven rows with 257,466 ordinary edge differences, explicitly filling the remaining ladder quotas by the all-one map and traversing the resulting trees. These smaller examples test the packet geometry below the advertised thresholds, not the general choice of parameters. The unbounded results rely on the proofs and cited matching and simultaneous extension lemmas, **not** extrapolation of the replay.
