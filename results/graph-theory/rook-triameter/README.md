# Rook’s Triameter: a counterexample

**Target.** A machine-generated candidate in Ján Pastorek’s [AutoGraphForge](https://arxiv.org/abs/2609.03478) catalogue asserts that every nontrivial claw-free Eulerian graph satisfies θ(G)+2 ≤ tr(G). Here θ is the minimum number of cliques covering all vertices, and tr is the maximum sum of the three pairwise graph distances among three vertices. [Exact normalized statement, line 935](https://github.com/JanPastorek/AutoGraphForge/blob/4d1a8afc99447cacd2328cca20e47b6493e8dbc5/results/survivors_by_touch_normalised.txt#L935). Raw [line 987](https://github.com/JanPastorek/AutoGraphForge/blob/4d1a8afc99447cacd2328cca20e47b6493e8dbc5/results/survivors_by_touch.txt#L987) and line 991 are algebraic rearrangements of **one** candidate. “Rook’s Triameter” is our descriptive nickname, not its name in the source.

**Status: disproved.** Take the 25 cells of a 5-by-5 chessboard. Join distinct cells precisely when a rook can move between them in one move. The graph is connected, and all degrees are 8, hence Eulerian. The neighbors of a cell lie in its row or its column, two cliques. Any three such neighbors include two adjacent ones, so there is no induced claw.

Every pair of cells is at most two moves apart: for cells in different rows and columns, first change column, then row. Three diagonal cells are pairwise nonadjacent, so tr = 2+2+2 = 6. The five rows give a cover by five cliques. Conversely, no clique contains two of the five diagonal cells, so θ = 5. The proposed inequality reads **7 ≤ 6**, which is false.

**Family.** On an m-by-m board, m≥3, the same arguments give an even degree 2(m−1), no claw, tr = 6 and θ = m. The additive violation is m−4, so it is unbounded, not just a one-unit artifact.

**Verification.** Run `python3 verify.py` and `lean Proof.lean` (Lean 4.19.0, Std only). Python constructs the 25-vertex graph, checks all potential induced claws, runs breadth-first searches and independently maximizes over all triples. It also checks matching lower and upper clique-cover certificates. Lean checks the degree, the two-clique neighborhood property, paths of length at most two, separation on the diagonal, the five-color clique cover, impossibility with four labels, and the final strict numerical failure. The README connects these facts to the graph-theoretic definitions; the unbounded family is a mathematical proof rather than a Lean theorem.

**Prior-art scope.** The rook graph and its elementary metric and clique facts are standard. On 6 December 2026 we checked the pinned source catalogue, the source repository’s public issues, the vjdad4m/maths result index, and searches for triameter with clique cover, Eulerian/claw-free, rook graphs and AutoGraphForge. We found no prior explicit resolution of this exact candidate in those checks. This is not a claim of publication priority or a new theorem about rook graphs.

## Smaller witness: 15 vertices

Take a complete graph on five vertices and attach one private leaf to each vertex. Let `G` be its line graph: one vertex per base edge, adjacent when their base edges share an endpoint. This is the standard middle graph of the five-vertex complete graph. The original 25-vertex rook witness and its unbounded family above are unchanged.

- The five pendant-edge vertices have degree 4 and the ten clique-edge vertices degree 8. The graph is connected, hence Eulerian. It is claw-free: neighbors of a base edge in the line graph can be covered by the two cliques of edges incident to its endpoints.
- Two disjoint base edges have distinct clique endpoints, joined by a base edge. In the line graph this gives a path of length two, so all distances are at most two. Three pendant-edge vertices have distance two pairwise, giving triameter exactly 6.
- The stars of the five clique vertices cover the line graph by five cliques. The five pendant-edge vertices are independent, so five cliques are also necessary. The proposed inequality again reads **7 ≤ 6**.

**Restricted sharpness.** In any connected claw-free graph of triameter at most 6, an independent set of size `k ≥ 3` has every pair at distance exactly two: extend the pair to an independent triple, whose other two distances are each at least two. Every pair of the independent set therefore has an outside common neighbor. No outside vertex can be a common neighbor for two distinct pairs, since it would be adjacent to at least three mutually nonadjacent vertices and induce a claw. Thus the graph has at least `k + k(k−1)/2` vertices. The same complete-graph-plus-leaves construction attains the bound, and is Eulerian for odd `k` because its degrees are `k−1` and `2k−2`. In particular 15 is sharp for witnesses with triameter at most 6 and an independent five-set. We do **not** claim it is the smallest counterexample without those restrictions.

**Replay.** Run `python3 verify_middle.py` and `lean MiddleWitness.lean` (Lean 4.19.0, Std only). Python checks all distances, all possible claws, degrees, and matching lower and upper clique-cover certificates. Graph6: `N?BDKmNXaihfKuIlbLw`. Lean checks finite graph facts and the numerical violation; the restricted order bound is the argument above.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
