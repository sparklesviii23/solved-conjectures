# Proof of Conjecture 8

Conjecture 8 in [Cusack, Powers and Bekmetjev, §7](https://cusack.hope.edu/Papers/DoppelgangersFinalPublishedVersion.pdf#page=7) is true.

Let k≥2, Q=2^k, B=Q/4=2^{k−2}, r the number of positive parts of a partition of Q. Let R be a clique consisting of x and Q more vertices grouped as Y_1,…,Y_r of the given part sizes. Vertex z_i is joined to Y_i and to v_0; append the path v_0,…,v_{k−2}. These and the clique edges are all edges of J=J_{k,P}. For ordinary pebbling (spend two to send one across one edge) we show

    π(J)=F(B),   F(t)=Q+max(4t, 2t+r).

Thus π(J)=max(2Q,3Q/2+r), precisely the proposed answer. The finite k=2 check is included at the end; all k≥3 are proved symbolically. A packet means two pebbles at a common site; retain the possible odd singleton separately.

## Lower bounds (all k)

Root at v_{k−2}. A stack of 2Q−1 at x cannot reach the target by the distance weight Σ C(v)·2^{−dist(v,target)}. For the other bound place 6B−1 at x and one singleton in each Y_i. Suppose some solution exists. Retain acyclic directed move counts (deleting cycles improves balances and acyclic nonnegative balances execute in topological order). Discard moves not leading to the target, so the path is oriented toward that end, and no move goes from v_0 back to z_i. Write l_i for the number of moves z_i→v_0; reaching the target requires Σ l_i≥B.

Across the set Y_i∪{z_i} measure net **move counts** entering from the rest of the clique (incoming count minus outgoing count). This net is at least 4l_i−1. Indeed, if the number of z_i→Y_i moves is h, then at least 2l_i+2h moves Y_i→z_i are needed; the Y_i stock balance, starting with one pebble and paying two for every departure, requires net ≥4l_i+3h−1, even ignoring additional losses. Further, net is nonnegative when l_i=0: a first departure to the rest of the clique needs at least one arrival, and algebraically if there are J≥1 such departures then net ≥4l_i+3h+J−1≥0; if none then it is nonnegative by definition. Thus net ≥3l_i for every i. Summing cancels internal clique transfers between different groups. Net moves out of x are therefore at least 3B, impossible from 6B−1 initial pebbles, since incoming moves cannot increase its net export capacity. This establishes the second lower bound 6B+r.

## A transfer estimate from the clique and its gates

For 1≤t≤B, if R and the z_i cannot supply t arrivals at v_0, using no other stock, they together hold at most F(t)−1 pebbles.

To prove this, first send the h available gate packets directly. Assume h<t, else done. Put a=t−h, let δ_i∈{0,1} be residual gate stock, and b_i the number of odd sites in Y_i. Let P_R be the number of packets in R. Then |R|_stock ≤ 2P_R+1+Σ b_i. Write m_i=b_i+δ_i and m=Σ m_i.

Allocate a demanded arrivals as integers l_i≥0 with Σ l_i=a. For each positive l_i need 2l_i−δ_i pebbles at z_i from Y_i. Each costs at most two R packets, or just one up to b_i times. Indeed, any packet assigned to a distinct odd gateway site in Y_i can be sent there and relayed using its singleton. If already there, send the packet directly to z_i. Further deposits can use pairs of packets sent to a single site there, or one packet directly if already in Y_i. All packet and singleton resources are disjoint, even if at the same vertex. Thus a sufficient packet budget is 4a−L, where

    L=Σ_i [min(2l_i,m_i)+δ_i·1_{l_i>0}].

This is just 2(2l_i−δ_i)−min(2l_i−δ_i,b_i) for the corresponding cost when l_i>0. In failure, P_R≤4a−L−1 for each allocation. Therefore original mass at R and the gates is at most 2h+8a−1+m−2L.

There is an allocation satisfying

    m−2L ≤ Q−4a+max(0,r−2a).

In fact, write E=Σ floor(m_i/2), O=#{i:m_i odd}. If E<a, use all E full discounts first, then assign one additional arrival to each of min(O,a−E) odd groups, completing arbitrarily. This gives L≥2E+min(O,a−E), so m−2L≤max(0,r−2a) since m=2E+O, and Q≥4a. If E≥a, allocate the a arrivals within the full discounts, covering as many different groups with δ_i=1 and b_i≥1 as possible. Let w be the number of such groups. Each has at least one full discount, so L≥2a+min(w,a). Moreover m≤Q+w, because only these groups can exceed their part size by one. This yields m−2L≤Q−4a+w−2min(w,a)≤Q−4a+max(0,r−2a).

Consequently the original mass is ≤2h+F(a)−1≤F(t)−1, since F increases by at least two per integer step. This proves the estimate.

## Path targets v_j (all k)

Put T=2^j. A stock n_i at v_i for i≤j contributes a total of L=Σ_{i=0}^j 2^i n_i toward a threshold T, measured at v_0; with A additional arrivals at v_0, greedily moving toward v_j supplies floor((L+A)/T) there. In failure L<T, so R and gates fail to send T−L, hence contain at most F(T−L)−1. The left path part i≤j has at most L pebbles. The part strictly beyond v_j has at most 2^{k−2−j}−1=B/T−1, since a stack at its far end is the most expensive and greedy propagation along the path suffices. Total mass in failure is ≤F(T)−1+(B/T−1)≤F(B)−1 because B/T−1≤2(B−T). This includes j=0 and the far endpoint.

## Remaining targets for k≥3, so B≥2

Let l be the number obtained at v_0 by greedily moving the path stock back down to v_0 (including any initial stock there). That path, including v_0, initially has at most B(l+1)−1 pebbles, by the same weighted-path identity. If h packets are gathered from a chosen set of gates to v_0, then path mass plus 2h is at most B(l+h+1)−1. Denote L=l+h.

**Target in R.** In failure R is binary with target empty. Encode its stock by b_i≤|Y_i|: if target x, count singletons in Y_i; if target in Y_j, count as usual except b_j also includes the possible x singleton in the vacant slot of the target. Thus Σ b_i is exactly the R stock. Call a group active if b_i>0. Two pebbles at an active z_i suffice, since either Y_i contains a singleton or the target itself is adjacent; four always suffice via Y_i. Gather all h gate packets to v_0 and let δ_i be their binary residues.

* Some active gate has δ_i=1: L≤1, giving total ≤ Q+r+2B−1.
* There is an active gate, but none has δ_i=1: L≤3. Moreover Σ(b_i+δ_i)≤Q as each residual singleton belongs to an inactive group. Total ≤Q+4B−1.
* No active gate, but some δ_i=1: L≤5, giving total ≤r+6B−1.
* Neither: L≤7, giving total ≤8B−1.

Each bound is at most F(B)−1.

**Target z_i.** Its stock is zero. Gather h packets from all other gates, with at most r−1 singletons left there. L≤1. R has at most one packet, because two could be sent through a Y_i vertex. If it has exactly one, Y_i must be empty since a singleton there would relay it. Consequently R has at most Q+2 pebbles: at most Q odd sites plus one packet, or no packet at all. The failure mass is bounded by

    (Q+2)+(r−1)+(2B−1)=6B+r.

Equality would require L=1, every other gate with a residual singleton, and R containing one packet with every vertex outside Y_i odd and |Y_i|=1. In particular there is another group, since Q≥8. Use the packet to supply its gate z_j via an odd Y_j site (directly if the packet is there). The new pair at z_j sends one more to v_0, reaching two there, a contradiction. So total is at most 6B+r−1≤F(B)−1.

## Finite base k=2

There are five partitions of four. The [replay](replay.cjs) exhausts the placements of the stated budget at each empty target. An occupied target already has one pebble. Every recursive move reduces the total stock by one. The radix-16 integer key is exact: each coordinate is at most 10 and there are at most ten vertices.

The replay verifies all 597,597 placements. The lower bounds above apply without a change at k=2. This completes the proof.
