# Counterexample and corrected criterion for Conjecture 9

Conjecture 9 in [Cusack, Powers and Bekmetjev, §7](https://cusack.hope.edu/Papers/DoppelgangersFinalPublishedVersion.pdf#page=7) is false. Use the notation in the [proof of Conjecture 8](conjecture-8.md). Let o be the number of odd parts of the partition. The corrected criterion is

    J_{k,P} is a Lemke graph if and only if o > 2 max(0, r − Q/2).

## Counterexample

The original criterion predicts that whenever r>Q/2+1 the graph J is not Lemke. Take k=3 and P=(3,1,1,1,1,1). Then Q=8, B=2, r=6>5, and π=18 by the preceding proof (only its upper bound is needed here).

Place 21 at x and one on each of the eight Y vertices. All other sites are empty. Mass plus occupied count is 29+9=38>36. Indeed mass plus odd count is also 38. Two pebbles cannot reach v_1:

Normalize a solution to an acyclic directed multigraph trimmed to ancestors of the target as before, so all moves incident to v_0 go into v_0 from the gates or out to v_1. Let l_i count z_i→v_0, so Σ l_i≥4. Let A_i count moves from the rest of the clique into Y_i, J_i the reverse, h_i moves z_i→Y_i, and D_i moves Y_i→z_i. We have D_i≥2l_i+2h_i. Since Y_i starts with zero packet slots and only arrivals can increase the packet count, by at most one per arrival, A_i+h_i≥D_i+J_i; hence A_i−J_i≥2l_i. Mass balance also gives p_i+A_i+h_i≥2D_i+2J_i, so A_i−J_i≥4l_i−p_i. Thus

    Σ(A_i−J_i) ≥ Σ [2l_i+max(0,2l_i−p_i)] ≥ 8+3=11.

Indeed the differences 2l_i−p_i are six odd numbers summing to ≥0, so their positive parts sum to at least 3. But the left-hand side is the net export from x after cancellation of intergroup moves, at most floor(21/2)=10, a contradiction.

The [replay](replay.cjs) also checks the cut bound by enumerating the 126 allocations of four deliveries. Each term in the bound is nondecreasing. Allocations of more than four deliveries cannot reduce the cost.

## Proof of the corrected criterion

Write Q=2^k, B=Q/4, k≥2. The r positive parts p_i of a partition of Q have o odd parts; necessarily o is even. A clique R has one site x and Q sites partitioned into sets Y_i of size p_i. A gate z_i joins Y_i completely and is adjacent to v_0, with path v_0,…,v_{k−2}. There are no further edges. Let π=max(2Q,3Q/2+r) be this graph’s pebbling number, proved separately. The order is n=Q+r+k. A stock C admits ordinary pebbling moves (spend two at a vertex to send one to a neighbor). Define

    h(C)=(|C|+#odd sites)/2,      H(C)=(|C|+#occupied sites)/2.

**Sharp bound.** Over all choices of target and stock failing to put two pebbles there, the separate maxima of h and H coincide and equal

    2Q + o/2.

Consequently the largest possible ordinary-support excess |C|+q−2π, and also the largest odd-count excess, equal o−2max(0,r−Q/2). In particular J is Lemke iff o>2max(0,r−Q/2), and this is also exactly when J fails odd-two. The expression is nonnegative, since Q≥o+2(r−o)=2r−o. The two notions need not coincide for other graphs.

## 1. Sharp lower bound at the tail

Set 2Q+o−1 at x and one on every Y site, nothing elsewhere. Every occupied site is odd and h=H=2Q+o/2. Target v_{k−2}. Supposing a solution, remove directed cycles from its multiset of moves (balances only improve) and retain only moves leading to the target; the resulting nonnegative balances execute in topological order. Thus no move goes from v_0 to any gate. With l_i moves z_i→v_0, we require Σ l_i≥2B=Q/2.

Let A_i count moves from the rest of the clique into Y_i, J_i the reverse, u_i the moves z_i→Y_i, and D_i the moves Y_i→z_i. We have D_i≥2l_i+2u_i. Since Y_i starts with zero disjoint packets (pairs), arrivals increase that count by at most one each, internal moves cannot increase it and departures use a packet, A_i+u_i≥D_i+J_i. Mass balance also gives p_i+A_i+u_i≥2D_i+2J_i. Hence

    A_i−J_i ≥ 2l_i + max(0,2l_i−p_i).

The differences 2l_i−p_i sum to ≥0 and o of them are odd, so their positive parts sum to ≥o/2. Summing the net exports cancels transfers between groups, requiring at least Q+o/2 net moves out of x, one more than available. This proves the lower bound. It suffices to upper-bound H, because h≤H always.

## 2. A sharp bound for the clique and gates together

For any integer 1≤t≤2B, if R and the gates alone fail to send t arrivals to v_0, then

    H(R and gates) ≤ 6B + t + o/2.                       (1)

Send all g gate packets directly, leaving δ_i∈{0,1} at gate i. Let E be the number of gates with **positive even** starting mass. Their starting height in total is g+Σδ_i+E/2. In failure, a=t−g>0. Let b_i be the number of occupied sites of Y_i, not just its odd ones, and m_i=b_i+δ_i, m=Σm_i. Write P_R for the count of packets in R; then H(R)≤P_R+1+Σb_i.

For any allocation l_i≥0, Σl_i=a, a sufficient number of R packets to supply the remaining arrivals is 4a−L, with

    L=Σ_i [min(2l_i,m_i)+δ_i·1_{l_i>0}].

Indeed, when l_i>0 the gate needs 2l_i−δ_i incoming pebbles. Up to b_i of these can cost only one R packet each. Select those occupied relay sites first: if there is an available packet there already, use its own packet to move directly to the gate. Reserve all such moves first across all groups. The other selected sites each have a singleton and relay one imported packet each. Remaining ordinary moves cost at most two R packets each: if possible use a packet already in the group directly, else send two packets there and relay. These budgets use disjoint initial packets. For l_i>0 the resulting cost is 2(2l_i−δ_i)−min(2l_i−δ_i,b_i), as asserted.

Therefore in failure P_R≤4a−L−1, so

    H(R and gates) ≤ 4a+g+(m−L)+E/2.                     (2)

In fact write

    F(t)=max(Q+r+t, Q+2t, Q/2+o/2+3t, 4t).

For ANY integer t≥1, the sharp maximum of H for such failure is F(t), and likewise for h. To prove this, m−L is nondecreasing in each b_i for any fixed allocation, so it suffices to bound it using b_i=p_i. Set u=Σδ_i and w=Σ floor((p_i+δ_i)/2)≥(Q−o)/2. For each group the successive increases of L per assignment are nonincreasing: the first increase is 3 when δ_i=1, the rest are 2s and possibly one 1, then zeros. Across all groups there are u marginal gains of 3, w−u gains of 2, and Q+u−2w gains of 1. The a largest gains can be taken together, breaking ties in prefix order within each group. Thus

    min(m−L) ≤ max(Q+u−3a, Q−2a, Q−w−a, −u).

The four affine terms follow by exhausting the successive gain levels. In (2), a=t−g, E≤g and u+E≤r, proving H≤F(t): the first term yields Q+t+u+E/2≤Q+t+r, the second Q+2t−g+E/2, the third Q−w+3t−2g+E/2, and the last 4t−3g−u+E/2. Since F has all slopes ≥1, and F(2B)=8B+o/2 by o≥2r−Q, (1) follows.

For sharpness of the first term put 2t−1 at x and one on every Y vertex and every gate. Only t−1 packets are available; the count cannot increase internally, and each delivery to v_0 uses one. For the other three terms put one on every Y vertex and none at gates. As in §1, t deliveries would require at least

    P=max(2t, 4t−Q, 3t−Q/2+o/2)

net exports from x. Indeed the positive parts of d_i=2l_i−p_i sum to at least max(0, 2t−Q, t−Q/2+o/2), by Σ d_i≥2t−Q, Σ|d_i|≥o. Thus 2P−1 at x fails, with h=H=Q+P.

## 3. Path targets

Set s=2. It suffices to show that a stock which fails to deliver s pebbles to any target has height at most F(sB). The preceding transfer bound applies to each of the admissible graphs J, with no additional edges.

For target v_j let T=2^j. Stock on the path from v_0 through v_j contributes W=Σ_{i=0}^j 2^i C(v_i), in units at v_0. With additional arrivals A at v_0, sequential moves toward v_j supply floor((A+W)/T). In failure t=sT−W>0, and the clique and gates fail to send t. Since the height of the left path segment is at most W, §2 and the slopes of F bound their joint height by F(sT).

The portion strictly beyond v_j has X=B/T. If X=1 it is empty; otherwise its mass cannot exceed sX−1 since greedy concentration from the far end would then give s. Its occupied count is at most log₂X≤X−1, so its H is at most ((s+1)X−2)/2≤s(X−1)≤s(B−T), using X,s≥2. The slopes of F give H≤F(sB). The sharp lower construction in §2 with t=sB is on the tail target.

## 4. Nonpath targets

The case k=2 is the finite base below. Let k≥3 and B≥2. Assume failure with H>F(2B)≥π. Since the support size is at most the order and the order is at most π, an occupied target would permit reserving one pebble and using π others. The target is empty, so |C|≥π+(π−n)+2≥π+3: here π−n≥2B−k≥1. Any strategy that delivers one from a substock of at most three pebbles would therefore give two by applying the pebbling number to the remaining stock. In particular no target neighbor contains a pair.

 Let l be the number obtained at v_0 by greedily pushing all the path stock there, and g the number of packets at gates other than the target. Set L=l+g. Path H is at most B(l+1)/2: its mass plus occupied count is at most Σ_{i=0}^{k−2}2^{k−2−i}C(v_i)+1≤B(l+1), since every site except the far endpoint has coefficient ≥2. If d gates are occupied, then path plus gate H is at most B(L+1)/2+d, since B≥2.

*Target in R.* R is binary. If target x, let b_i count occupied sites in Y_i. If target in Y_j, let b_j also include the possible singleton at x, in place of its vacant target slot. Then b=Σ b_i is the actual R height, and b_i≤p_i. A group is active if b_i>0. Each unit of b_i allows a shot to the target from a pair at gate i: use a distinct occupied Y_i relay or shoot directly if that gate is adjacent to the target. An active gate cannot have any packet initially since that would produce one shot using at most three initial pebbles. Write w for the number of occupied active gates.

A baseline of 8 units at v_0 pays for any shot, through a gate and then through its Y_i. An active credit saves 4. For each distinct occupied gate used, save at least another 2 once: if its starting mass is odd, use the retained singleton after sending packets to v_0, reducing the cost by 2. If positive even it is inactive, so retain one packet rather than send it to v_0; this reduces the ordinary-shot cost by 4 and L by 1, for a net saving of 3. These strategies may reuse the same gate for multiple shots, the occupied-gate saving being charged only once.

For b≥2 choose c=min(s,b) active shots, covering at least min(w,c) distinct occupied active gates. Then failure implies

    L≤8s−4c−2min(w,c)−1,
    H≤sQ+b+d−2Bc−B min(w,c).

If w≤c, use b+d≤Q+w, since each inactive gate can be charged to a vacant Y slot, and c≥2. This gives H≤sQ. If w>c, then c=s and b+d≤Q+r; hence H≤sQ+Q+r−3Bs≤sQ+r−sB. Both bounds are at most F(sB), by o≥2r−Q.

For b=1 take one active shot and cover at least min(d,s−1) occupied gates using the other slots or the active shot itself. Therefore H≤sQ+1+d−2B−B min(d,s−1)≤sQ+max(0,r−sB). For b=0 likewise H≤sQ+d−B min(d,s)≤sQ+max(0,r−sB). This rules out every R target.

*Target z_i.* R has P packets. From R alone one can make m=floor(P/2) shots, or m=ceil(P/2) if Y_i is occupied. In the latter case the first shot can use a single packet (if an occupied site already has a packet, use it directly); additional shots cost at most two packets apiece. In failure m<s and L≤2(s−m)−1. When Y_i is empty, H(R)≤Q+P; if occupied it is at most Q+1+P. Thus in either case H(R)≤Q+1+Bm since B≥2. Adding the path and at most r−1 other gates gives H≤Q+r+Bs≤F(sB).

## 5. Finite base k=2

The [replay](replay.cjs) uses all five partitions of four. A placement of mass at least twice the pebbling number gives two by splitting it. For a smaller placement with height above the claimed maximum, an occupied target or a pair at a target neighbor gives two by the argument used above. Thus enumerate the remaining placements with empty target and binary neighbors. Every move reduces the mass. Once a pebble reaches the root, reserve it and search for one more. Removing a pebble that has reached the target does not lose a winning route: in an acyclic route trimmed to ancestors of the target the target has no outgoing moves.

The replay tests 8,231,698 residual placements and delivers two in every case. The lower stock in §1 attains the claimed height for every partition. This proves the sharp bound and the corrected criterion.
