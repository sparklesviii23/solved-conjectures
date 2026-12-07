# Sharp replacement for the triameter bound

[Original conjecture and counterexample](README.md) · [Exact finite replay](verify-diamonds.js)

Let `tr(G)` be the triameter, `γ(G)` the ordinary domination number, and `γₒ(G)` the outer-connected domination number. For every connected claw-free graph on at least three vertices,
$$
  \operatorname{tr}(G) \le 6\gamma(G)-1 \le 6\gamma_o(G)-1.
$$
There are connected chordal claw-free graphs attaining both inequalities for each positive value of the domination number. Thus `6γₒ−1` is the exact maximum as a function of `γₒ` in the conjecture's connected class, not just an asymptotically sharp slope.

## Upper bound

The general bound `tr ≤ 6γ` is due to [Das, arXiv version, Corollary 3.6](https://arxiv.org/pdf/1804.01088#page=6). Here is a direct proof that also identifies the shortcut available in a claw-free graph.

Choose a minimum dominating set `S` of size `k`. Assign each vertex to a center in `S` at distance at most one, assigning each center to itself. Join two centers in an auxiliary graph if some original edge crosses their two classes. This graph is connected, and its edges can be represented by walks of length at most three in the original graph. Fix a spanning tree of the auxiliary graph with these walks as edge representatives.

For a triple of distinct original vertices, attach three formal leaves to the auxiliary tree, one at the assigned center of each vertex. Represent their pendant edges by the corresponding length-zero or length-one walks. The three tree paths between the formal leaves represent walks between the original vertices. Each edge of the minimal subtree connecting the leaves is used twice. Its total represented length is at most `3(k−1)+3=3k`, hence the sum of the three original distances is at most `6k`.

If the subtree uses less than this full length, the bound is already strict. Otherwise it uses all three pendant edges with length one, and every center edge it uses has length three. At its median center the subtree has three branches of positive represented length. Examine the first original vertex after the median on each branch. If two coincide, the walk between those two leaves can skip both traversals of that first edge. If they are distinct, claw-freeness makes at least two adjacent, allowing their two edges through the median to be replaced by one. In either case the pair's distance is strictly shorter than its represented walk. Integrality yields `tr ≤ 6k−1`. Every outer-connected dominating set is a dominating set, giving the second inequality.

## Equality at each domination number

A diamond has two nonadjacent ports `Lᵢ,Rᵢ` and adjacent hubs `Aᵢ,Bᵢ`, both adjacent to both ports. Chain `k` diamonds by the bridges `RᵢLᵢ₊₁`. Add one new vertex `x` adjacent precisely to `L₁,A₁,B₁`.

The diamonds are chordal. The augmented first block is a four-clique on `L₁,A₁,B₁,x` with `R₁` joined to `A₁,B₁`, hence also chordal. Bridges do not create cycles. At an ordinary hub the other hub connects its two port neighbors; at a port the two hubs are adjacent and there is at most one bridge neighbor. At either augmented hub the other hub is adjacent to every remaining neighbor, and the remaining neighbors `L₁,R₁,x` are not independent since `L₁x` is an edge. At `L₁` and `x` the neighbors form a clique. Thus the graph is claw-free.

Every dominating set meets every diamond, allowing `x` as part of the first block, because each hub has all its neighbors within that block. One hub `Aᵢ` per block dominates and leaves a connected complement: the port–`Bᵢ`–port chain with `x` attached to its first block. Hence `γ=γₒ=k`. The triple `(x,L₁,Rₖ)` has distances `1,3k−1,3k−1` by the bridges and the port distances (both `x` and `L₁` are at distance two from `R₁`). It attains `6k−1`.

## A smaller counterexample to the original conjecture

Instead, take **two unaugmented diamonds** and attach a length-two tail at `L₁`. This is a ten-vertex chordal claw-free graph. One hub from each diamond and the tail tip form an outer-connected dominating set; any dominating set must meet both diamonds and also select the tail tip or its predecessor, so `γₒ=3`. Layers along the graph have indices 0 to 7, starting at the tail tip and ending at `R₂`. Distances across layers are their index differences; a repeated layer is a hub pair at distance one in an interior layer. The largest triple sum is 14, attained by the two ends and `L₁`. The proposed bound gives only 13. No minimum-order claim is made.

The finite replay checks claw-freeness, a perfect elimination order, distances and the given outer-connected dominating sets. It exhausts smaller dominating sets on the small instances. The universal bound and equality family are proved above, not inferred from the replay. The existing Lean artifact applies to the original thirteen-vertex witness, not this extension.
