# Gordon game: the local limit of uniform supplied endgames

Research note (14 Dec 2026). This concerns the uniform measure on **boards**, not the distribution induced by a random history, optimal play or a forced construction. It does not determine the empty-board winner.

## 1. Scope and reachability

Fix any legal prefix of q=O(√p) moves in the ordinary additive game, with visited vertices V₀ (including 0), spent nonzero colors T₀, and endpoint a. Suppose r/√p→c>0 as primes p increase. A compatible board consists of an r-element set D of nonzero colors outside T₀, current vertex x=−ΣD outside V₀, and an r-element set Y of unvisited vertices outside V₀∪{x}. These conditions are necessary when the intervening play is nonempty. Choose a compatible board uniformly.

* At every fixed depth its continuation tree converges in law to a Galton–Watson tree with Poisson(λ) offspring, λ=c².
* If c≤1, with probability tending to 1 the **whole reachable directed graph** is a rooted outward tree with no repeated colors, so the fixed partition of dec14-gordon-terminal.md decides the root without residual minimax.
* If c≤√e, with probability tending to 1 the outcome is certified by bounded-horizon minimax for any prescribed depth tending to infinity, however slowly. The limiting losing probability for the player about to move is the unique q*∈(0,1) satisfying q*=exp(−λq*). At c=1 this is approximately .567143.
* If q+r+1≤√p, these statements concern the **uniform distribution on all reachable boards of size r after that very prefix**, for sufficiently large p. This follows by the reachability argument of dec14-gordon-universal.md §1, using [Müyesser–Pokrovskiy, Theorem 6.9](https://link.springer.com/article/10.1007/s00222-025-01328-x). Indeed for C=F_p*∖(D∪T₀), V=F_p∖(V₀∪Y∪{x}), we have |V|+1=|C|≥p−√p and ΣC=x−a. The directed difference-color path from a to x through V supplies the intervening legal history. Above this size threshold no such universal reachability assertion is used.

## 2. Counting finite directed shapes

Sample D uniformly first, excluding x∈V₀, then Y uniformly. This is the uniform board law since the number of possible Y does not vary. Before conditioning, the excluded event has probability O(p^{−1/2}): expose all but the last increment in an ordered sample for D, then at most q+1 last choices are bad. The same estimate holds if any bounded number of distinct admissible colors have already been conditioned to be in D. Thus for every prescribed set of l=O(1) distinct admissible increments the conditional inclusion probability is

    (1+o(1)) (r)_l/(p−1−q)_l ∼ c^l p^{−l/2},

uniformly, using falling factorials. Moreover any fixed m=O(1) distinct nonzero offsets z₁,…,z_m from the root x give x+z_i outside V₀ with conditional probability 1−O_m(p^{−1/2}), by the same last-choice argument. When allowed, inclusion of those m heads in Y has probability (r)_m/(p−q−2)_m ∼ c^m p^{−m/2}.

Form the digraph on {x}∪Y with arcs y→z for z∈Y, z−y∈D. Translate the root to 0. For a fixed finite rooted outward tree H of m edges, count injective rooted embeddings as a not-necessarily-induced subgraph. With all tree edge colors distinct and admissible there are (1+o(1))p^m possible offset assignments: color choices are independent coordinates along tree edges, and pairwise vertex or color coincidences cost a bounded number of proper linear equations while each T₀ exclusion costs O(√p) forbidden values. By the probabilities above the expected count of these embeddings tends to c^{2m}=λ^m. For l<m distinct colors the assignments number O_H(p^l), by grouping equal colors; the expected count is O_H(p^{(l−m)/2})=o(1).

Embeddings with any additional fixed arc between two embedded vertices (other than a prescribed tree edge) contribute o(1). For distinct tree colors, if the extra difference is fresh its inclusion costs O(p^{−1/2}); if it equals a tree color, this is a nontrivial linear equality in the edge coordinates. Indeed the unique signed tree path sum equals a single edge variable identically only on that already prescribed directed edge (p>2). Embeddings with repeated tree colors were negligible already. It follows also that every fixed reachable loopless directed pattern rooted at x, with more than a spanning outward tree of arcs, has expected embedding count o(1): apply the preceding bound to a spanning outward tree plus one extra arc.

## 3. Neighborhood law

Fix h. View only arcs out of vertices at directed distance less than h. For a rooted outward tree H of height at most h let I be the number of vertices at depth <h, and, for each embedding, let B count arcs from these I vertices to targets outside the image of H. For any fixed k≥0,

    E Σ_{embeddings} (B)_k → λ^m (Iλ)^k.

Indeed when the k additional ordered targets are distinct, attach k new leaves at any of I^k choices of parents and apply §2. If two extra arcs share a target, the resulting bounded pattern has an excess arc, negligible by §2. The finite inclusion-exclusion inequalities for B=0 now give, by taking the number of terms to infinity after p,

    E Σ_{embeddings} 1_{B=0} → λ^m exp(−Iλ).

Extra arcs between embedded vertices and repeated colors contribute o(1). Consequently the probability that this explored radius-h neighborhood is exactly H, with distinct colors, tends to λ^m exp(−Iλ)/|Aut_root(H)|. This is precisely the Poisson(λ) offspring formula, obtained by multiplying offspring probabilities and grouping identical child subtrees recursively. The probabilities over all finite height-h shapes sum to 1 in the limit. On the indicated event the legal game to that horizon is the same outward tree, since no branch repeats any head or color.

For λ≤1 the limiting branching process becomes extinct almost surely: its extinction probability is the increasing limit from 0 of a↦exp(λ(a−1)), whose only fixed point in [0,1] is 1. Thus taking h large and then p large, with arbitrarily high probability the observed tree stops strictly before depth h. In this case it is the entire reachable graph. At leaves, every incoming arc is a first-stage winning arc. Ascend the tree: when all legal successor arcs are excluded, the parent arc is marked winning. If instead a successor arc is winning, the parent incoming arc is excluded since the unique possible path to the parent cannot have consumed that successor's color or target. Explicitly, in the predecessor test of terminal.md its color is forced, and cannot be matched to any earlier arc (or the direct test at the root applies). An unreachable arc can already have been excluded because its ancestral path was pruned, which cannot obstruct this induction for arcs still unresolved. Thus the fixed partition decides the root.

## 4. Winner law

At horizon 0 declare the root unknown without inspection. At each larger horizon certify losing when every child is certified winning (including no children), and certify winning if some child is certified losing. Any such certificate holds without a horizon restriction. Write P_h and N_h for the two probabilities under the limiting tree. The Poisson formula gives P₀=N₀=0 and

    P_{h+1}=exp(−λ(1−N_h)),     N_{h+1}=1−exp(−λ P_h).

Both increase with h. If a=lim P_h, b=lim(1−N_h), then a≤b, a=exp(−λ b), b=exp(−λ a). A strict gap b/a=exp(t), t>0, requires

    λ = [t/(1−exp(−t))] exp(t/(exp(t)−1)) > e.

Indeed the log of the displayed expression tends to 1 at t↓0, and its derivative is 1/t−t exp(t)/(exp(t)−1)²>0, since 2 sinh(t/2)>t. Hence a=b=q* for λ≤e. By §3 the fixed-h finite-board certificate probabilities converge to these tree probabilities. Taking h large, and using monotonicity to dominate by any diverging finite-board horizon, proves the certification and outcome statements.

The argument gives no claim on forcing specific boards against an opponent, and does not identify the limiting winner distribution at λ>e.
