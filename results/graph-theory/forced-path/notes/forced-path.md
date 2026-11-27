# Candidate proof of Conjecture 19

Fix an integer k ≥ 3. Put B = binom(k+2,3) − k and M = B+1. Start with the path v₀,…,vₖ. Take disjoint independent sets Z,A₁,…,Aₖ of size M, disjoint from the path. For 1 ≤ i ≤ k, join each vertex of Aᵢ to all of Z and to precisely the spine vertices vᵢ,…,vₖ. These and the path edges are all the edges. The graph is finite, simple and connected. Color the spine alternately with colors 1 and 2, use color 1 on Z, and color all Aᵢ with color 3.

Write e for the number of edges. In the comparison orientation, direct the spine in increasing order and direct every edge incident with any Aᵢ away from Aᵢ. Each vertex of Z is a sink. From a vertex of Aᵢ every reachable vertex other than itself is an out-neighbor, since its spine neighborhood is a suffix. From vⱼ the only reachable vertices other than itself are later spine vertices, at their spine distances. Thus the contribution beyond the e arcs is exactly

    Σ_{d=2}^k d(k+1−d) = binom(k+2,3) − k = B.

Here binom(k+2,3) counts triples (s,t,h) with 0 ≤ s ≤ h < t ≤ k by identifying them with the three distinct integers s,h+1,t+1 in [0,k+1]. Removing the k adjacent pairs gives the displayed expression.

Take any orientation D with W(D) ≤ e+B. In particular every minimizer qualifies. Call a vertex bad if it is an endpoint of a reachable ordered pair of distinct nonadjacent vertices. Each such ordered pair contributes at least 2 in addition to the e arc contributions. There are at most B/2 such pairs, hence at most B bad vertices in the whole graph. Reachability in the reverse direction across an edge can only add to the score, so cycles cause no exception.

Choose a vertex z in Z and one aᵢ in each Aᵢ, all outside the bad set. The edges between z and the chosen aᵢ point uniformly toward z or uniformly away from z. Otherwise a directed two-edge path through z would join two distinct nonadjacent chosen vertices. Reversing all arcs preserves every distance after swapping the ordered endpoints, as well as the bad set and the existence of a directed path of length k. We can therefore assume all aᵢ point to z.

For each i, the edge between aᵢ and vᵢ points to vᵢ. Indeed vᵢ → aᵢ → z would join nonneighbors and make z bad. Now vᵢ → vᵢ₋₁ would give aᵢ → vᵢ → vᵢ₋₁, making aᵢ bad because its neighborhood excludes vᵢ₋₁. Thus vᵢ₋₁ → vᵢ for every i. The spine itself is a directed simple path of k edges. Before a global reversal it is the same path in the opposite order.

This argument applies to the full sublevel set W(D) ≤ e+B. It requires no assertion about which of its orientations minimize W.

## Source convention

Section 4 uses shortest directed distances on ordered pairs with value zero for unreachable pairs. The statement above addresses Conjecture 19 on page 9. [Survey](https://arxiv.org/pdf/2303.11405)

## A sparser construction using disjoint copies

Keep the same spine and B. Use L = floor(B/2)+1 copies. Copy t has vertices zₜ and aₜ,ᵢ for 1 ≤ i ≤ k. Join aₜ,ᵢ to zₜ and to every vⱼ with j ≥ i. There are no edges between auxiliary vertices in different copies. The same coloring works. With all auxiliary arcs pointing away from aₜ,ᵢ and the spine directed forward, the suffix argument still gives W = |E|+B.

Suppose the spine has both a forward and a backward edge. In each copy there must be a directed two-edge path whose endpoints are distinct nonneighbors and include a vertex private to that copy. To see this, suppose such a path is absent within one copy. All edges incident to zₜ point the same way, since two oppositely oriented incident edges would give such a path between two auxiliary vertices. Reverse the orientation if necessary so that all aₜ,ᵢ point to zₜ. Each aₜ,ᵢ must point to vᵢ since vᵢ and zₜ are nonneighbors. Each vᵢ₋₁ must then point to vᵢ since vᵢ₋₁ and aₜ,ᵢ are nonneighbors. This contradicts the mixed orientation of the spine, which remains mixed under reversal.

Choose one such ordered endpoint pair per copy. These pairs are distinct since the vertices shared by two copies all belong to the spine, and each chosen pair has a private endpoint. Their directed distances in the full graph are exactly 2. The two-edge path remains present, and its endpoints remain nonadjacent. Thus W ≥ |E|+2L > |E|+B for every orientation with a broken spine. This comparison establishes the same universal candidate with fewer auxiliary edges and avoids counting all bad vertices.

At k=3 the construction has 20 vertices, 39 edges and comparison score 46. A broken spine forces score at least 47. With only three copies a broken spine can have score 36, below the comparison score 37. This establishes sharpness of four copies for the stated sublevel implication at k=3.

## Lean-checked version

ForcedPath.lean proves ForcedPath.Vertex.forcedPath : ForcedPath.Target for the disjoint-copy construction. It uses C = k(k+1)² and L = C+1. In the comparison orientation each nonarc of positive directed distance has both endpoints on the spine. Its distance is at most k. Summing this allowance over all (k+1)² ordered spine pairs gives W ≤ |E|+C. For a mixed spine the proved lower bound |E|+2L exceeds this upper bound strictly. This choice of L proves the existential target without requiring the sharp comparison score in Lean.
