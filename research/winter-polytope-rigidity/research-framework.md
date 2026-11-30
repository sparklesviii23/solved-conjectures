We now have a clear picture of the frontier on Winter's Strong Conjecture (Conjecture 1.2) after Turns 1–5. Execute the following 3-rung ladder decisively to either **construct a certified counterexample** or **advance directly to a general proof**. Do not spend time searching for 3D–3D counterexamples: by Grünbaum's theorem every $d$-polytope ($d \ge 4$) has a $K_5$ minor (non-planar), so no 3-polytope shares a graph with any $\ge 4$-polytope, and by Whitney's theorem + Winter's Theorem 4.7 all $\le 3$-dimensional pairs are already proved.

---

### Baseline: aligned support and exact edge inequalities

Use the convention D_ij = ||p_i-p_j||² − ||q_i-q_j||². Translate the marks to zero and identify the spans of an aligned support S in a common Euclidean space. For an aligned label r and any label u, write δ_u = ||p_u||² − ||q_u||² ≤ 0. The exact identity is

    D_ur = δ_u + 2(q_u − p_u)·p_r.

Thus D_ur ≥ 0 implies (q_u − p_u)·p_r ≥ −δ_u/2. Retain this stronger bound and the internal edge contractions when testing a cluster. The split-apex triangular bipyramid and elongated triangular pyramid are controls for the method. Their symmetric arguments require their particular geometric hypotheses.

### Rung 1: Counterexample Search on Small Candidate Graphs ($\dim \ge 4$, Different Face Lattices, $\ge 2$ Nonedges)
By Winter Theorem 4.7 + Turn 5 (`support-propagation.md`), any counterexample MUST have:
1. $\dim(P), \dim(Q) \ge 4$ with **different face lattices** and the **same 1-skeleton**, and
2. **At least 2 expanding nonedges** ($D_{ij} < 0$).

Start with the proposed seven-vertex candidate graph **$G = K_7 - 2K_2$** (7 vertices, 2 disjoint nonedges):
- $P \subset \mathbb{R}^5$: the 3-fold pyramid over a square $\operatorname{Pyr}_3(C_4)$ (1D Gale diagram $\{+,+,-,-,0,0,0\}$).
- $Q \subset \mathbb{R}^4$: a 4-polytope with 2D Gale diagram clustered at 3 rays of sizes $(2, 2, 3)$ so the only two nonedges are the two size-2 clusters.

**Task 1.** Validate the proposed Gale realizations first. Build a feasibility search with epigraph variable t and one inequality ||x−p_i||² − ||y−q_i||² ≤ t per label. Optimize t over both realizations and marks, enforcing weak edge contractions, the exact candidate hull graph, and y represented by strictly positive weights on all Q vertices. Use a positive trial margin for weights, dimension and edge exposure in numerical runs, and record the margins used. Fix translations and a common scale to avoid collapse. Keep x in the affine span of P. Start with these families:

1. K₇ − 2K₂ in dimensions 5 and 4.
2. K₈ − P₃ in dimensions 5 and 4, or 4 and 4.
3. K₈ − 2K₂ and K₈ − 3K₂ in dimensions 4 and 4, or 5 and 4.

**Candidate found.** Verify the graph and ranks in exact arithmetic. Certify each edge with a functional equal on its endpoints and strictly smaller on the other vertices. Certify each nonedge via exact infeasibility of that exposure system or an explicit segment-intersection certificate. Check every weak edge and radius inequality, interiority and noncongruence. Use the fixed-pair decision test in minimum-power.md if direct reconstruction fails. Check t = 0 candidates exactly as well as t < 0 candidates.

**Search inconclusive.** Record the realized families, parameter coverage, and best feasible residuals. Use numerical multipliers to guess exact obstructions, then move to Rung 2. A numerical failure to find a witness gives no exclusion of the family.

### Rung 2: Two expanding nonedges

Let H₋ consist of pairs with D_ij < 0, including only nonedges because edges contract. For each pattern, enumerate the maximal independent sets and solve the linear feasibility system Σa_i q_i = y, Σa_i = 1, a_i ≥ 0 on each. Use the actual positive support of a feasible solution as the aligned set. Never infer that all labels in an independent set receive positive weight. The alignment follows from the variance argument in Rung 3.

- **Adjacent pairs uv and uw.** Test the two support domains V \ {u} and V \ {v,w}. In any feasible domain, use the exact radius and half-space inequalities, and both segment intersections, to test propagation. In the branch where both domains are infeasible, extract separating hyperplanes for their two convex hulls and combine them with the matched metric inequalities.
- **Disjoint pairs u₁v₁ and u₂v₂.** Test all four domains obtained by dropping one endpoint from each pair. For feasible domains, use the two segment intersections and the nonnegative defect between the dropped endpoints when both belong to distinct pairs. For the remaining branch, where y lies outside all four hulls, keep the full barycentric constraints and test the metric obstruction in Rung 3. The diagonals of a square show why segment replacement alone cannot handle this branch.

### Rung 3: General expanding-nonedge graph

1. For any a ≥ 0 with Σa_i = 1 and q(a) = y, the exact identity is

       Σ_{i<j} a_i a_j D_ij
         = Σ_i a_i (||p_i−x||² − ||q_i−y||²) − ||p(a)−x||² ≤ 0.

   If a is supported on an independent set of H₋, the left side is nonnegative. Equality forces p(a) = x, zero active radius defects and zero pair defects on the positive support. Use these equalities as the anchor for propagation.
2. If no independent support is feasible, use the full fiber {a ≥ 0 : Σa_i = 1, Σa_i q_i = y}. On this fiber the left side is an affine function minus ||p(a)||², hence concave. Maximize it with the linear fiber constraints. A positive exact certificate excludes the proposed matched configuration and mark. A nonpositive maximum leaves the full radius constraints and the origin-independent power tests available. Seek exact dual certificates or additional graph-specific constraints in this branch.
3. Keep a finite-instance computation separate from a uniform proof. Generalize only once the assumptions and certificate are explicit.

Deliverables: replay scripts and a certified witness or a scoped search report for Rung 1, plus written proofs, precise reductions, or explicit slack examples for Rungs 2–3.
