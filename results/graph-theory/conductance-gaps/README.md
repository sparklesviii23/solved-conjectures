# Conductance gaps above 2/3

**Status: proved in the stated model.** [Replay](verify.sh) · [Verification log](verification.txt) · [Evidence ledger](../../../README.md#evidence-ledger)

Computer-assisted proof of Question 1.7 in Bassan, Simon, Skerman and Spiro, https://arxiv.org/html/2612.13221v1 . A finite simple graph without isolates and with h>2/3 must be a star, K3, K5, or K5 minus an edge. Their conductances are respectively 1, 1, 3/4, 5/7. No claim of priority or Lean verification.

## Reductions

A disconnected graph has h=0. A nonstar tree has a bridge with an edge on both sides and hence h≤1/3. In any other connected graph with h>2/3 the same bridge observation means all attachments to its nonempty 2-core H are direct leaves. Adding leaves cannot increase conductance: lift the minimizing cut of H so each leaf stays on its neighbor's side; crossing edges are unchanged and both volumes weakly increase. Hence h(H)>2/3. H has minimum degree at least two. If removing a vertex disconnects H, each component is nontrivial. One has volume at most half the total. For this component S there are at least |S|−1 internal edges and at most |S| crossing edges, giving h≤|S|/(3|S|−2)≤1/2. Thus H is 2-connected. Once H is classified, it has maximum degree ≤4. No leaf can attach: if v has t≥1 leaves, isolate v together with those leaves. Its boundary is d_H(v)≤4, one side has t internal edges, and the other at least one because H−v is connected with at least two vertices. The conductance is at most d_H(v)/(d_H(v)+2)≤2/3.

## Two cut bounds

Let n,m denote order and edge count, and d_i be degrees in decreasing order. Use an st-numbering of the 2-connected graph with the first and second highest-degree vertices as endpoints (add the endpoint edge if missing; this does not create any earlier/later neighbor for interior vertices). Every nontrivial prefix and its complement are connected. Prefix volumes straddle m with intermediate step at most d_3, so one misses m by at most d_3/2. Its cut crosses at most m−n+2 edges. Therefore m+d_3≤3n−6 implies h≤2/3. Also, a prefix of size floor(n/2) and its complement give h≤2/3 when m≤3n−6 for even n or m≤3n−8 for odd n: both sides have at least floor(n/2)−1 internal edges and the crossing is ≤m−n+2.

For the second bound, pair vertices (pad one isolated dummy if needed) and split each pair randomly between the sides. Let Q be the number of paired edges and B the signed difference of the volumes. The expected crossing is (m+E Q)/2; expected smaller volume is m−E|B|/2. It suffices to have 3E Q+2E|B|≤m, by averaging the difference of numerator and two-thirds of denominator. For pairs fixed in descending degree order, Q≤floor(n/2) and |B|≤n−1. In particular m≥7n/2 is sufficient.

## Large orders (n≥81)

In the remaining dense case m≥3n−7, greedily pair nonadjacent vertices in each equal-degree class. The unpaired vertices of degree d form a clique and, for 2≤d≤9, there are at most d of them: a clique of size d+1 would be a proper isolated component. Remove one maximum-degree vertex from the residual count and count it separately whether paired or not, along with a possible dummy. Since degrees d≥10 cost at least eight units of excess degree d−2, the number U of residual vertices is bounded by

    U ≤ 2 + sum_{d=2}^9 d(1−(d−2)/8) + (2m−2n−Δ+2)/8
      = 43/2 + (2m−2n−Δ+2)/8.

Pair the residuals in descending degree order. At most U/2 paired pairs are edges. The sum of degree differences is at most Δ, as the earlier equal-degree pairs contribute zero. Thus 3E Q+2E|B|≤3U/2+2Δ≤(6m+23n+493)/16, where Δ≤n−1. This is at most m when n≥81 and m≥3n−7.

## Intermediate orders (17–80)

It remains to test ceil((9n−18)/4)≤m<7n/2, since failure of the first cut bound implies d_3≥L=max(2,3n−5−m) and m≥3d_3−3. For each (n,m), the integer replay chooses t∈{2,4,6}. Pair the highest t degrees consecutively, then pair the remaining N=n−t+(n mod 2) vertices by a uniform random perfect matching (include a zero dummy when n odd). Let S be the sum of the top degrees and z the highest residual degree. Then

    E Q ≤ t/2 + (m−S+binom(t,2))/(N−1).
    E B² ≤ sum_{j=1}^{t/2}(d_{2j−1}−d_{2j})²
        + N/(N−1) ((z−2)(2m−S−2(n−t)) + 4(n mod 2)).

The second bound uses the random matching's mean sum of squared degree gaps, N/(N−1) times the sum of squared deviations from the mean; centering instead at 2 only increases it, and (x−2)²≤(z−2)(x−2) for every real residual degree x. Use 2E|B|≤R+E B²/R with R=(2m−3t−12)/4. For fixed z, the resulting bound for 3E Q+2E|B| is convex in the top degrees. Its maximum occurs among vertices of the ordered box n−1≥d_1≥...≥d_t≥z with d_3≥L. These vertices are runs of n−1, L, and z when z<L, with at least three entries ≥L, or just n−1 and z otherwise. To see this, group equal coordinates: any common value not pinned to a defining bound can be moved slightly up or down, so cannot occur at a vertex. For t=2 enforce z≥L instead. check_graph_bound.py checks all these vertices by integer arithmetic, choosing one t that works for the entire (n,m) cell.

## Small orders (3–16)

If Δ>m/2, deletion of a maximum-degree vertex leaves a connected graph. Therefore Δ=n−1 and the remainder is a tree. If this tree is not a star, an internal edge splits it into two parts of at least two vertices. The smaller side of size s has conductance at most (s+1)/(3s−1)≤3/5 in the cone. If the tree is a star with ℓ leaves, ℓ=1 gives K3; otherwise take the tree's center with floor(ℓ/2) of its leaves, giving h≤(ℓ+1)/(ℓ+1+2 floor(ℓ/2))≤2/3.

For Δ≤m/2, filter.cpp enumerates sorted graphical degree lists and applies only necessary cut tests. The bin-partition test works by selecting uniformly r of k bins, where r=ceil((k+2)/3), provided the sum of the r largest volumes is ≤m. Expected cut divided by expected smaller volume is at most (k−r)/(k−1)≤2/3. Its pairing test uses E|B|≤sqrt(sum of squared degree gaps). An adjacent pair of vertices with summed degrees at most min(m,6) already violates strict h>2/3, so such edges are forbidden.

back.cpp explores remaining graph realizations by fixing neighbors of each vertex in order and rejecting any closed subset with volume ≤m and six times its internal edge count at least its volume. With the same target degree and identical adjacencies to the previously fixed vertices, unprocessed vertices are interchangeable; the enumeration needs one representative for each number chosen from such a class. It leaves only the two order-five degree lists (4,4,4,4,4) and (4,4,4,3,3), which uniquely realize K5 and K5 minus one edge. Direct enumeration of cuts verifies their values.

## Replay

Run bash verify.sh (Python 3 and g++). The small-order check can take a minute. The results are exact combinatorial enumeration and integer inequalities, not floating-point tests.

## Research updates

- 2026-12-09: Reduced the problem to 2-connected cores and combined an analytic large-order argument with exact finite checks.
- 2026-12-10: Reran the integer verifier for orders 3 through 80; the proof covers all orders.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
