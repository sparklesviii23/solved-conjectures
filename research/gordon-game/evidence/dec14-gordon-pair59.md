# Gordon: hitting one of two specified vertices beyond the square-root scale

Research note, 14 Dec 2026, extending the two-vertex case of dec14-gordon-targets03.md. This is a constructive forcing result, not the winner of the full game.

**Theorem.** For all sufficiently large primes p, at any position of the additive Gordon game with t≤10⁻²³ p^(5/9) visited vertices, prescribe two different vertices. The side about to move can force at least one of the two to have been visited in at most 1000t+1 of their turns. The bound is uniform in the board; the two vertices may be specified when the position is reached. In particular the result extends to every fixed number of targets, visiting all but one, by repeated application with a smaller constant in the hypothesis. It does not assert that an individually specified target can be hit.

Use ordinary additive positions. Scale by the difference of the two targets so that they are a,a+1. The game requires nonrepeated colors (increments) and nonrepeated vertices. Let V_i be the visited vertices and T_i the spent colors with zero included at the beginning of round i, before the designated player moves. Both sets have size t+2(i−1). The horizon is n=1000t full rounds and one further designated turn. There is no possibility of running out of ordinary legal moves, since at most |T_i|+|V_i| colors are then excluded and n=o(p).

Take any immediate hit whenever possible. Otherwise write

    x_i = current vertex,      q_i = a−x_i,
    e_i = designated increment,    d_i = opposing increment.
    q_{i+1} = q_i−e_i−d_i.

Suppose for contradiction there is a play against our rule avoiding both targets. In particular q_i,q_i+1 are both in T_i for every i: here and below q_i+1 means the field element one above q_i, whereas q_{i+1} has the subscript i+1. The q_i for different rounds are distinct.

## 1. Paid pairs and attacks

Call q paid at round i when q,q+1∈T_i. Let

    K_i = {q paid: a−q∉V_i},        C_i = T_i+[−L,L],         L=1000.

We always play e_i outside C_i. If possible play such an e_i landing at some a−q with q∈K_i; call this an attack. Otherwise the round is quiet, so

    q_i−K_i ⊆ C_i.                                                 (1)

Let A be the number of attacks among the n rounds. Divide the final T_{n+1} into its nonempty maximal consecutive runs on the field cycle of step 1. If there are h runs, there are exactly |T_{n+1}|−h paid pairs. Each run containing k of the e_i contains at least (k−1)L elements, because those colors have pairwise circular distances greater than L. Thus h≥n−|T_{n+1}|/L. The n starting positions and A attacks pay n+A distinct pairs, by the nonrepetition of vertices. Hence

    A ≤ t + (t+2n)/L ≤ n/100.                                     (2)

Each q_j for 1≤j≤n not initially paid first becomes paid at some round i<j. Since e_i creates no pair on its own, the other increment d_i creates that pair, and

    q_j = d_i−b,        b∈{0,1}.                                  (3)

Call (i,j) a charge. There are at least n−t charges, and at most two per i.

## 2. Small queues and local compression

Put

    B=10⁴,    δ=10⁻³²,    J=10⁴⁸,
    m=⌊p/(100n)⌋,     l=⌊m/J⌋.

As p grows in the stated range, m≥p/(200n), l≥m/(2J), and l tends to infinity uniformly. Write |C_i|≤Bn/2, |T_i|≤3n.

In every quiet round exclude illegal e and all those in C_i. Also exclude the O(|T_i|+1) choices for which an opponent's new denial q_{i+1} could be a **newly** paid pair. Indeed if that pair uses d_i, it has q_{i+1}=d_i−b and the other element d_i+1−2b lies in T_i∪{e_i}. Thus 2d_i=q_i−e_i+b and, for each b and each old element, there is one possible e_i; taking the other element to be e_i gives one equation with coefficient 3. A pair using e_i without d_i is impossible. Consequently q_{i+1}∈K_i whenever both targets remain denied.

If |K_i|≤m, exclude also every e_i allowing d_i±1∈T_i∪{e_i} at any q_{i+1}∈K_i. This excludes at most m(2|T_i|+2) choices, by d_i=q_i−e_i−q_{i+1} and invertibility of 2. This and the previous exclusions total <p. No charged i can be such a quiet round, since d_i makes no pair. If m≥3n this already contradicts n−t≤2A. Hence assume m<3n, so l≤3n/J.

For quiet i with |K_i|>m define the prospective starts

    H_i={h: |(h−K_i)∖C_i|≤m/4}.

Every quiet start q_k with i<k≤min(n,i+l) belongs to H_i. Indeed |K_i∖K_k|≤2l by monotone payments and vertex use, and |C_k∖C_i|≤2l(2L+1); these losses sum to <m/4. Apply (1) at k. By counting incidences and by using a common subset of K_i for any two h,h′ in H_i,

    |H_i|≤2|C_i|≤Bn,          |H_i−H_i|≤2|C_i|²/m≤B²n²/m.          (4)

For the second inequality, every difference h−h′ has ≥m/2 representations (h−q)−(h′−q) in C_i−C_i.

## 3. Preventing rapid returns and popular old offsets

For each quiet large-queue i with |H_i|≥l/2 perform the following extra exclusions; call such a round eligible. Define

    P_i={u: |{h∈H_i:h−u∈C_i}|≥l/8}.

We have

    |H_i+H_i| ≤ 2 B⁴ n⁴/(m² l),
    |H_i+P_i| ≤ 8 |H_i+H_i| |C_i| / l.                           (5)

The second follows since each value h′+u has ≥l/8 distinct representations as (h+h′)−(h−u) in (H_i+H_i)−C_i. For the first, apply |H+H|≤|H−H|²/|H| to (4). For completeness, choose nonempty X⊆−H minimizing K=|X+H|/|X|. Then |X+H+C|≤K|X+C| for any nonempty finite C: induct on |C| and on adding c to a nonempty C′ consider X′={x∈X:x+c∈X+C′}. The increase on the left is at most |X+H|−|X′+H|≤K(|X|−|X′|), precisely K times the increase on the right before scaling. Apply with C=H to obtain |H+H|≤K²|X|≤|H−H|²/|H|.

Exclude e_i in

    q_i − ( H_i + (H_i ∪ P_i) + {0,1} ).                         (6)

Thus whenever q_{i+1}∈H_i, a charged q_j from i is outside both H_i and P_i by (3). The cost is <p/10: the first bound in (5) is ≤4B⁴ J n⁴/m³, and the second is ≤64B⁵ J² n⁵/m⁴. Using m≥p/(200n), the first is o(p) and the second ≤10¹²⁸ n⁹/p⁴ ≤10⁻⁵²p since n≤10⁻²⁰p^(5/9).

## 4. Preventing concentration on newly spent offsets

Partition the n rounds into consecutive blocks of l rounds with the last truncated. In each block maintain a set D of the d_i of eligible rounds so far with q_{i+1}∈H_i. Its evolution is entirely known when making the next choice, and |D|≤l. At every eligible i of the block, before e_i is played form

    R={z: #{(u,v,w)∈D³ : z+u=v+w}>δl²}.

Then |R|≤l/δ. Exclude e_i∈q_i−(H_i+R); this costs at most Bnl/δ≤Bp/(100Jδ)<p/10. It guarantees that if d_i is added to D then d_i∉R. Together with earlier restrictions these exclusions still leave a legal choice of e_i. This specifies a deterministic rule (any tie may be settled arbitrarily).

For a set S let E(S) count ordered quadruples in S⁴ with first-two sum equal to last-two sum. Each new element of D creates ≤4δl² quadruples involving it once, and ≤6l+1 involving it more than once, by fixing two occupied positions and solving one linear equality, or all four occupied. Exactly three occurrences are impossible. Therefore the final D of each block satisfies

    E(D) ≤ 5δ l³                                                       (7)

for all sufficiently large p. This requirement only uses l→∞.

## 5. Accounting for charges

Keep only charges (i,j) with i,i+1,j quiet, i≤n−l, and at most l/4 attacks among i+1,…,i+l. This discards ≤5A by the three quiet requirements, ≤2l at the end, and ≤8A by the attack count (each attack belongs to ≤l windows, and at most two charges have a given i). By (2) more than n/2 charges remain.

For each remaining charge, i is eligible: its queue must be large, and at least 3l/4 distinct future starts lie in H_i. In particular q_{i+1}∈H_i, so d_i belongs to the D for that block. By (6), q_j∉H_i∪P_i. Hence j>i+l and at every quiet k in i+1,…,i+l, the paid q_j is still unvisited, giving

    q_k−q_j ∈ C_k.

Fewer than l/8 of these differences are in C_i by q_j∉P_i and distinctness. Thus at least 5l/8 of the k give q_k−q_j∈C_k∖C_i.

For one block of originating indices i, let X be the starts q_k of that block and the next, |X|≤2l. Let C consist of all colors newly spent in those two blocks plus [−L,L], so |C|≤4l(2L+1)≤Bl. Each of the incidences just counted gives, by (3),

    q_k−d_i ∈ C−b,          q_k∈X, d_i∈D, b∈{0,1}.

For fixed b no incidence is duplicated: d_i fixes i, q_k fixes k, and q_j=d_i−b fixes j. By Cauchy–Schwarz the count for a fixed b is at most

    √|C| (E(X) E(D))^(1/4) ≤ √B (40δ)^(1/4) l²,

using E(X)≤|X|³. Indeed the sum of the squares of the difference multiplicities for X−D is the inner product of the multiplicity functions for X−X and D−D. By (7) the displayed coefficient is <10⁻⁵. Therefore this block originates fewer than 10⁻⁴ l remaining charges. Over ≤n/l+1 blocks this contradicts the lower bound n/2.

This completes the proof. The gain over square-root prefix length depends on paying both the delayed charge to old offsets in §3 and the many overlapping new offsets in §4; ignoring either would not establish the theorem.
