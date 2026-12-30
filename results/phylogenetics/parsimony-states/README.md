# A sharp state bound for maximum parsimony distance

**Original question.** At maximum parsimony distance k, must there be a maximizing character, convex on one tree, that uses at most k+1 states?

**Source:** [Source](https://arxiv.org/abs/2506.09888)

**Research thread:** [Research thread #9](https://github.com/sparklesviii23/solved-conjectures/issues/9).

**Claim.** Let T and U be finite unrooted binary phylogenetic trees on the same labeled leaf set. If their maximum parsimony distance is k, there is a character convex on one tree, attaining that distance, with at most k+1 used states. In particular four suffice at distance three, independently of the number of leaves.

The score is the minimum number of changed edges over all extensions of the leaf states. The proof uses unordered states and unit cost per change. Proposition 1 of the source supplies examples requiring k+1 states for every positive k. [Source paper](https://arxiv.org/pdf/2506.09888)

## 1. A lower bound that survives relabeling

Work first on a single tree U with character P. Subdivide any edge to form a binary root. This preserves the optimal score since the least cost of joining two prescribed endpoint states through a degree-two vertex equals the cost of the original edge.

Run the ordinary Fitch upward recursion on P. A leaf carries its singleton state set. At an internal vertex with child sets A,B, pass up their intersection if nonempty, otherwise their union. At each intersection step also **record A∪B**. At the end record the root set. Denote the resulting multiset of nonempty sets by L. Multiplicity matters. It depends only on the original character, tree, and rooting, so it is the same for every proposed merger.

Write ρ(S)=|S|−1 for nonempty S. Then

    score(U,P) = ∑ over S in L of ρ(S).                              (1)

Indeed, count the ranks of the completed records and of the sets still active in the upward pass. They start at zero. A disjoint union increases their sum by one. An intersection step preserves it because ρ(A)+ρ(B)=ρ(A∪B)+ρ(A∩B). Thus the total equals the Fitch score. To recall why Fitch scores exactly, the minimum cost below a vertex including its edge to a prescribed parent state y has the form s+[y∉F]. For child sets A,B the minimum above the two child constants is the minimum over z of [y≠z]+[z∉A]+[z∉B]. This is [y∉A∩B] when the intersection is nonempty, and 1+[y∉A∪B] otherwise. The leaf case is immediate, and minimizing at the root removes the parent term.

**Relabeling lemma.** For any map φ of states, and any number of leaves or states,

    score(U,φP) ≥ ∑ over S in L of ρ(φS).                             (2)

Here φS is the set of images. Fix any extension of the relabeled character. At a vertex v with original Fitch set F and prescribed parent state y, its subtree cost including the parent edge is at least

    ∑ ρ(φS) over completed records in that subtree + |φF ∖ {y}|.      (3)

The root record is still active in (3). At a leaf (3) is equality. At an internal vertex write z for its assigned state and apply (3) to the children with parent z. Their two active contributions add to

    |φA ∖ {z}| + |φB ∖ {z}|.

* At a union step this is at least |φ(A∪B) ∖ {z}|, the new active contribution.
* At an intersection step, inclusion-exclusion writes the sum as |φ(A∪B) ∖ {z}| + |(φA∩φB) ∖ {z}|. The first term is at least ρ(φ(A∪B)), paying for the completed record. The second is at least |φ(A∩B) ∖ {z}|, paying for the new active set.

In either case the parent edge pays [y≠z], which bounds the increase on replacing z by y in the active contribution. This proves (3). At the root choose the virtual parent equal to its assigned state, so its cost is zero. The final active contribution is at least the rank of the root image. Minimize over extensions to get (2). In particular, merging states may enlarge an intersection beyond the image of the original intersection; the containment in the second case has the required direction.

## 2. Sum of drops for a forest of mergers

Let d(ab) be the score drop on U when a single pair of distinct states a,b is identified. Equations (1) and (2) imply

    d(ab) ≤ number of records S containing both a and b.               (4)

Indeed the rank of an image under this map drops by exactly one on precisely those records. For any forest E on the original states, sum (4) over its edges. Within each nonempty S the induced forest has at most |S|−1 edges. Thus

    ∑ over ab in E of d(ab) ≤ score(U,P).                             (5)

All mergers in the sum are evaluated separately on the original P. No bound on the score, number of states, or number of leaves enters (5).

## 3. Choosing and reducing the optimal character

Take an optimal character and orient T,U so its lower score is on T. Such a maximizer exists because there are finitely many leaf partitions. Choose a minimum-change extension on T. Every monochromatic component meets a leaf: a leafless component could be recolored to a neighbor's state, strictly decreasing the changes. Give each component its own state. This refines the leaf partition. The refined score on T equals the old score, since the displayed extension realizes one less change than the number of new states, the lower bound for any character with that many states. Its score on U cannot decrease: mapping refined states back takes every extension to one of the old character at no greater cost. The definition of distance bounds the new gap by k, so the refined character is still optimal and is convex on T.

Call this character P and write r for its number of states. Its scores on T,U are respectively r−1 and r−1+k. Contract the monochromatic components of a convex extension on T. These are precisely r components, one per used state, and their quotient is a tree E with r−1 edges.

If r>k+1, then 2(r−1)>r−1+k. Apply (5) on U with this E. Some edge ab has integer drop at most one. Its merger on T gives score exactly r−2: the components are adjacent and the new character still uses r−1 states. Its score on U is at least r−2+k. The distance bounds the difference from above by k, so equality holds and the drop on U is exactly one. This yields a convex optimum with one fewer state. Repetition terminates at r≤k+1.

At r=k+1 the strict counting inequality becomes equality. If every edge drops at least two on U, (5) forces every drop to equal two. This happens already for an incompatible pair of quartet splits with the two-state split character, whose scores are 1 and 2. For k=0 the constant character suffices.

## Verification scope

MergerBound.lean independently formalizes the single-merger message inequality directly for arbitrary rooted binary trees, arbitrary alphabets with decidable equality, and arbitrary assignments of the merged internal states. Its theorem MergerBound.rootBound bounds the original Fitch score minus the cost of any particular merged extension by the number of completed records containing both states plus the corresponding root indicator. Choosing a minimizing extension gives (4). Its local verification splits only on Boolean set-membership flags, including whether any untouched state occurs in both child sets. These flags work at every alphabet size.

Reproduce with `lean +leanprover/lean4:v4.34.0-rc1 MergerBound.lean`. The general-map lemma, rank sum, induced-forest bound, convex refinement and final descent are mathematical arguments provided above for independent review. The full phylogenetic-distance statement has not been kernel-checked.

ExactScore.lean subsequently verified attainment of both Fitch minima and the passage from MergerBound.rootBound to the actual single-merger score difference. See ExactScore.exactScore and ExactScore.mergerScoreDrop. The forest summation and final distance theorem still have the written proofs above.

FitchRecords.lean now checks (1), (4) and (5) for the spanning trees used in the descent, and extracts the small-drop edge under the strict inequality. The formalization uses a common original tree and transports each merger back to its original records. The remaining graph-theoretic bridge constructs the required state tree from a convex extension on the other phylogeny.

ConvexAdjacency.lean now constructs the required state tree from a minimum convex extension and proves exact one-change descent on both trees under the score-margin and optimality assumptions. The final minimum-state optimizer and the common-taxon unrooted distance model remain to be linked in Lean.

## Source correspondence and final verification

Section 2, Definitions 1 and 2 of the source use leaf-bijectively labeled finite trees with degrees 1 and 3, extensions to the used states, the minimum number of unequal endpoint pairs, and the maximum absolute score gap. Convexity means that the minimum equals the number of used states minus one. Section 7 proposes the sharp upper bound. The paper proves the upper bound 2k and gives lower-bound families. Neither that upper bound nor an external convex-optimizer theorem is a premise of the checked argument. [Original paper, §§2 and 7](https://arxiv.org/pdf/2506.09888)

To pass from the source graph to `ParsimonyDistance.XTree`, cut an arbitrary edge, direct both components away from its endpoints, and order each pair of children arbitrarily. An original degree-three vertex has exactly two children, including when it is a cut endpoint. A degree-one endpoint becomes a singleton half. In reverse, join the two roots by one edge and forget the orders. The original vertices, edges, and leaf labels are recovered up to isomorphism. Extensions of the original graph correspond bijectively to pairs of extensions of the two halves. Their change counts equal `edgeCost`, including the single joining edge. Thus each presentation has the same minimum on every character as the original graph, regardless of the chosen edge or child orders. This correspondence to the paper's graph definition is a mathematical argument. Lean starts at the two-halves presentation and proves the minimum identity in `unrootedMinimum`.

`CommonTaxa.Used` records a single surjective map from the common taxa, with a complete duplicate-free list of states. `restrictImage` verifies preservation of scores on every tree when the image is given its own alphabet. `distanceSpec` proves both attainment and the upper bound for all such characters. It obtains the maximum from bounded integer scores, so it requires neither a supplied optimizer nor enumeration of partitions.

`convexRefine` proves the initial refinement constructively at the level of the Fitch witness. Given an active root state, choose active states for both children. At least one child retains the parent state. A child retaining the state inherits the component tag. A change spends one fresh tag. The recursion witnesses every issued tag at a leaf and allocates disjoint fresh intervals to the two recursive calls. Pairing each color with its tag preserves the old coloring by projection. Exact extension cost and the distinct tag count squeeze the refined score to the number of observed states minus one. In `descend`, after merging two states, the new alphabet omits one endpoint, maps it to the surviving endpoint, and embeds injectively into the merger's coded alphabet. The new optimizer has one fewer observed state. The orientation is chosen from the absolute gap only after attaining the maximum.

The resulting theorem is `ParsimonyDistance.sharpStateBound`. It applies to all pairs on common taxa and also includes equal trees. Its specialization `fourStates` has no leaf bound. The argument only needs the single-pair and spanning-tree specializations of §1–2. The arbitrary-map inequality (2) is a written strengthening outside the checked dependency chain. Rebuild and replay with `sh audit.sh`.

Unrooted.lean now makes the independence of the distinguished edge and all child orders explicit. Its quotient identifies each presentation with a child reordering, an exchange of halves, or an adjacent change of cut. Each such move reconnects the same labeled graph. Cuts at any two edges of that graph are connected by successive moves along their intervening path, after which child reorderings and an exchange of halves account for all ordering choices. Unrooted.moveLength verifies score invariance before optimization. Unrooted.atDistance quantifies over quotient trees and a prescribed maximum absolute gap k.

## Scores on the source graph's named vertices

VertexGraph.Input has a vertex type, a list of unordered edges, and a list of vertex–taxon pairs. A feasible extension is a single function on all original vertices satisfying those pairs. Its mutation count sums one unit per listed edge with different endpoint values. VertexGraph.IsMaximum uses only these raw graph data. The two input trees may have different vertex types and share only the taxon type.

For a source tree, the following constructs the decomposition required by VertexGraph.atDistance. Choose an edge uv. Removing it separates the tree into the components of u and v, since a second path between its endpoints would be a cycle. Within either component, each vertex has a unique path to its cut endpoint. At a non-root vertex designate the first neighbor toward that endpoint as its parent. At the endpoint designate the vertex across the cut as its parent. Every other incident edge leads to a child. A degree-one vertex therefore has zero children and carries its given taxon. A degree-three vertex has two children, which can be taken in either order. Recursing through descendants terminates since each child has a proper subset of the parent's finite descendant set. The two child sets are disjoint by uniqueness of paths. Thus the resulting lists contain every vertex exactly once. Every edge except uv is encountered precisely at its child, and uv is inserted once between the roots. The source bijection on leaves gives exactly the required pins and the complete duplicate-free taxon list. These facts provide the fields distinct, covers, once, taxa, sameEdges, and samePins. A single-edge tree has two singleton branches and the same construction applies.

For such a decomposition, inputMinimum proves that the exact Fitch score is the attained minimum over the raw vertex functions. One direction reads a feasible function into both branch extensions. The converse assigns each minimizing extension's entries to their named vertices. Global vertex distinctness makes the assignment single-valued. The joining edge contributes its original unit change cost and the unordered-edge permutation preserves the sum. Consequently changing a valid decomposition preserves the minimum by uniqueness, without requiring a completeness theorem for the quotient presentation moves. VertexGraph.atDistance uses these graph minima in both the hypothesis and the conclusion. The construction of a decomposition from the source's connected, acyclic, degree-1-or-3 graph axioms is the written part of this argument.

## Construction from the source tree axioms in Lean

GraphAxioms.Source takes a finite vertex enumeration and an edge list, with each undirected edge entered once in either orientation. The neighbor table comes from both incidences of every edge. Its lists have no repeated neighbors or loops. Connectivity is reachability between every two vertices. Acyclicity forbids closing a path on at least three distinct vertices by an edge from its last vertex to its first. These are paths in the input graph. The degree and leaf-label conditions require degree one or three and a bijection from degree-one vertices to the common taxa. For scores, input forgets edge orientation and retains the original vertex–taxon pairs.

GraphAxioms.Source.decompose constructs a decomposition at **any specified input edge**. If its endpoints remained connected after deletion, loop erasure would produce a simple path between them. A path on one vertex would make the deleted edge a loop, and a path on two would use the deleted edge. A longer one would close a forbidden cycle. Reachability after deletion therefore supplies a cut whose only crossing edge is the specified edge.

SourceTree.build uses these cuts to traverse a half. At an internal vertex, erasing the parent leaves two distinct neighbors. Cutting the edge to the first child partitions the available vertices into two disjoint recursive pools after removing the current vertex. Both pools shrink. Each covers all neighbors of its members except for the incoming edge at its root. The produced halves have no repeated vertices and are disjoint. Their union contains a root and is closed under taking graph neighbors, so connectivity proves that it covers every vertex. At a degree-one vertex the recursion returns its leaf label. This includes a cut between two degree-one vertices.

To check the original edge list with multiplicity, assign an arbitrary natural weight to each unordered edge and sum the incident weights over the vertices of a half. Every internal edge contributes twice; the incoming edge contributes once. Adding the two identities reconstructs twice the total weight of the entire input. Taking a single-edge indicator as the weight proves equality of multiplicities for every edge. The raw pins match the traversed leaves by filtering the named vertices through the source label function. Thus neither a supplied decomposition nor an isomorphism to a quotient presentation is a hypothesis of GraphAxioms.Source.atDistance. GraphAxioms.Source.existsMaximum proves attainment for the raw graph scores, and GraphAxioms.Source.fourStates gives the requested distance-three specialization.

At the equality boundary in §3, the forest sum also constrains each Fitch record separately. Suppose the higher score is twice the number of adjacency edges and every adjacency merger on that tree drops the score by at least two. Then each edge drops exactly two and occurs together in exactly two records, with repeated records counted separately. Every record S induces exactly |S|−1 adjacency edges. Thus its states form a connected subtree (including the singleton case). Indeed, summing the lower floors, the actual drops, their pair-record budgets, and finally the record ranks gives a chain with equal endpoints. Each intermediate inequality is pointwise, so every term attains its own bound. FitchRecords.mergerEquality checks the numerical identities. In particular a disconnected record at the boundary suffices to recover a merger of drop at most one.

## Minimum-leaf equality via paths

For a character on n leaves with each state used once or twice, form the unique leaf-to-leaf path for each doubleton. Let p be the maximum number of these paths that are pairwise vertex-disjoint, allowing p=0. The exact parsimony score on this tree is n−1−p.

To prove the lower bound, take any extension and cut its change edges. If q doubletons have both leaves in the same component, their paths are monochromatic and vertex-disjoint since the q states differ. Thus q≤p. The components meeting leaves number exactly n−q: each contains one leaf except for the q containing a pair. The total number of components is one more than the change count, even when some components contain no leaf. This gives at least n−q−1≥n−p−1 changes.

For the matching upper bound, color p disjoint paths with their paired states and pin every remaining leaf individually. A path between two leaves has no third leaf as an internal vertex. These n−p disjoint connected sets can cover the tree by repeatedly adjoining any unassigned neighboring vertex to one set. The number of unassigned vertices strictly decreases, and connectedness guarantees a step whenever any remain. Contracting the final sets gives a tree with n−p−1 edges. Only those edges can change state.

One can compute p with a certificate. Root the tree anywhere and choose a remaining path P whose vertex nearest the root, x, has maximum depth among the paths' nearest vertices. Any remaining path Q that meets P at y contains x: both nearest vertices lie on the root-to-y path, and Q's is at or above x. Select P and remove every path through x. Induction on the strictly decreasing number of remaining paths yields disjoint selected paths and an equally large vertex set meeting every path. These certify the maximum packing from below and above.

In particular, at n=2k+2 with k+1 observed states and gap k, the verified equality profile gives exactly two leaves per state. The packing on each tree is between 1 and k+1. Their absolute difference is the exact gap, hence attaining k is equivalent to packings k+1 and 1, in either order. On the lower-score tree all pair paths are disjoint. On the higher-score tree they all pass through a single common vertex, by the hitting-set certificate. This criterion concerns the displayed character's gap. Establishing the distance of the pair and excluding alternative convex optimizers with fewer states require separate arguments.

### Recursive packing certificate for binary trees

PairedPaths.exactPacking formalizes the score formula on ExactScore.Tree. The
index `some x` reserves a path from the root to a leaf of state x, disjoint
from the completed paths. The index `none` reserves nothing. Cutting a fork
into its two children gives the certificate constructors directly. If a
completed path uses the fork, it crosses between the children, exposing two
ends of the same state (join). If an exposed path uses the fork, it continues
into just one child (left or right). Otherwise all completed paths lie strictly
inside the two children (skip). At a leaf the only options are an empty packing
or a reserved endpoint. These cases also reconstruct the paths, giving the
geometric interpretation of the recursive certificate. Subdividing an edge
to root an unrooted binary tree preserves disjointness of paths between original
leaves, since any such path using the new vertex traverses the entire old edge.

The upper bound for a certificate holds without any multiplicity assumption.
Charge a reserved path one unit when its state is absent from the Fitch active
set. Its charge plus the completed count cannot exceed n−1 minus the Fitch
score. For attainment, strengthen the induction to allow any active state that
occurs exactly once in the subtree to be reserved at the same optimal count.
At an overlap, a common active state occurs at least once in each child and
hence exactly once in each under the cap of two. Join the two reserved paths.
Every active state at that fork occurs in both children, so no singleton
reservation is required there. At a disjoint union, route a requested
reservation into its active child. This proves attainment including trees with
no paired leaves.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
