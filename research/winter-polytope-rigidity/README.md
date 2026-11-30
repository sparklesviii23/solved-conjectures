# Winter’s Strong Polytope Rigidity Conjecture Research Log

**November 30, 2026 · Paused after turn 7 · Astra 6.2 Medium**

The strongest completed argument in the worker’s notes says that a counterexample must have **two expanding nonedges with four distinct endpoints** under the given vertex matching. The worker also wrote exact exclusions for the proposed seven-vertex family in the 5D-to-4D direction and for the eight-vertex graph with two adjacent missing edges. The conjecture remains unresolved. The current route concerns disjoint expanding pairs whose segments in the long-edge polytope are disjoint.

## Problem and conventions

Winter’s Conjecture 1.2 compares convex polytopes $P$ and $Q$ with matched hull graphs. With $y$ strictly interior to $Q$, suppose matched edges in $Q$ are at most as long as those in $P$ and matched vertices are at least as far from $y$ as their counterparts are from the mark $x$ in $P$. The conjecture says the marked realizations are congruent. The affine dimensions may differ. Theorem 4.7 covers correspondences that preserve the full face lattice. The early 3D search idea was dropped after the source and graph constraints were checked. [Winter, Conjecture 1.2 and Theorem 4.7](https://arxiv.org/html/2302.14194)

In this log $D_{ij}=\|p_i-p_j\|^2-\|q_i-q_j\|^2$. An expanding nonedge has $D_{ij}<0$. For a fixed pair of realizations, define $H(y)=\min_x\max_i(\|x-p_i\|^2-\|y-q_i\|^2)$. A noncongruent pair with the required hull graph and edge inequalities gives a counterexample if $H(y)\le 0$ for an interior $y$.

## Turns 1–4 · Reducing the radius test

1. **Turn 1. Weighted balls.** The worker rewrote $H(y)$ as a maximum over probability weights of the weighted variance difference minus the squared distance from $y$ to the weighted mean in $Q$. A positive value excludes the required radius inequalities. An exact square and rhombus example showed that restricting the weights to cliques loses certificates. [Weighted ball reduction](origin-cover.md)
2. **Turn 2. Triangulation obstruction.** A rational six-vertex pair with common graph $K_6$ and dimensions 5 and 4 requires all six labels for a positive centered certificate at a specified interior point. Every simplex in the 4D realization has at most five labels. The replay checks all 15 pair defects and finds one nonzero defect. [Triangulation obstruction](triangulation-obstruction.md)
3. **Turn 3. Off-center certificates can be essential.** In a rational ten-vertex pair with dimensions 7 and 8, all 43 matched hull edges strictly contract. At the marked point, the maximum over centered weights is $-67453973/450000000$. An off-center certificate nevertheless has power at least $1391/900$ throughout $Q$. This example obstructs a centered-only proof strategy. Its positive power rules out a Winter counterexample. [Centered obstruction](centered-obstruction.md)
4. **Turn 4. Exact fixed-pair decision.** At an interior local minimum of $H$, some maximizing weight is centered at $y$. The worker also reduced the radius feasibility test for fixed $P,Q$ to finitely many linear stationarity systems and quadratic evaluations. A negative closed minimum can be perturbed to an interior witness. A zero minimum needs an interior feasibility check. The square and rhombus control exhibits a boundary zero. [Fixed-pair decision procedure](minimum-power.md)

## Turn 5 · Propagation from aligned vertices

We focused on the case where a set of supported labels is aligned in both realizations and its weighted means are the marks. A vertex adjacent to every supported label must have zero radius defect and zero defect on every edge to the support. This follows by averaging its edge defects with the centered weights. We discussed using an interior triangle of hull edges as a control and looking for vertices adjacent to only one or two of its corners.

The worker’s written argument went further. A counterexample cannot have just one expanding pair. It used the intersection of the nonedge segment with the hull of the remaining vertices and handled cases where both endpoint weights disappear. A pyramid-frustum control showed that connectivity alone supplies too little information to propagate alignment. For equal data and two interior marks, reversing the roles of the realizations also gave a necessary condition of at least two contracting nonedges. [Support propagation](support-propagation.md)

## The user’s three-part research framework

You supplied a route that starts with a counterexample search on small candidate graphs, then tackles adjacent and disjoint pairs of expanding nonedges, and finally looks for a general proof. We installed it in the Winter workspace and revised three parts before the worker read it.

- We retained the full edge bound for an aligned label $r$. With the marks translated to zero and $\delta_u=\|p_u\|^2-\|q_u\|^2$, the identity is $D_{ur}=\delta_u+2(q_u-p_u)\cdot p_r$.
- We replaced repeated segment swapping with explicit linear feasibility checks on independent supports. A square with both diagonals forbidden shows the geometric issue. Each independent support lies on an edge, so none represents the center. If all support tests fail, the revised route retains the full barycentric fiber and the metric inequalities.
- We required exact checks for any numerical candidate, including hull-edge exposure, nonedges, affine ranks, interiority, all metric inequalities and noncongruence. The search report separates sampled results from analytic exclusions. [Revised framework](research-framework.md)

## Turn 6 · Small graphs and a stronger necessary condition

The worker ran **17 bounded numerical fits** across seven graph and dimension combinations. The best reported feasible residual was approximately $4.35\times10^{-5}$, for the seven-vertex 5D-to-4D pair. All fitted residuals stayed positive. The eight-vertex families with disjoint missing edges remain open in this search. [Search methods and results](candidate-search.md)

The worker also gave two written exclusions. In the long-edge realization of $K_7$ with two disjoint edges removed and affine dimension five, the two missing segments intersect. An exact weighted squared-distance identity shows that intersecting segments cannot both expand when every cross-pair defect is nonnegative. The earlier single-pair theorem then excludes the ordered 5D-to-4D family, including zero residuals.

The second argument uses connectedness of strict upper level sets in a polytope’s hull graph. It allows simultaneous elimination when the expanding pairs form a star or triangle. Pairwise intersecting edges in a simple graph form a star or triangle, so any counterexample must have two **vertex-disjoint** expanding nonedges. This also excludes the eight-vertex graph with just two adjacent nonedges. With equal data and two interior marks, reversing the comparison requires a second matching of size two among contracting nonedges. [Block proof and support tests](separated-blocks.md)

## Turn 7 · Saved checkpoint

The next attempt started from an aligned support missing one endpoint from each expanding pair. It asked whether the two nonedge intersections can force the omitted vertices to align jointly, even if each intersection uses the other omitted vertex. The worker ran numerical coefficient tests and saved a rational five-dimensional geometry control. The arithmetic replay checks its affine relations and probes 168 integer directions for the two missing pairs. The control has no certified matched metric witness. The general joint extension argument was still in progress when the time limit stopped the worker. · [Geometry check](check_transfer.py)

## Verification and restart point

The three Python replays for the triangulation, centered obstruction and transfer geometry ran successfully when this log was assembled. The general arguments are written proofs and have no Lean formalization in this run. The numerical scan supplies evidence only for the sampled instances.

The run paused after roughly 15 minutes in its final work window. Future launches default to one problem per 15-minute session. For the next Winter session, resume the joint-extension test for two disjoint pairs. Treat the case with a feasible independent support separately from the case where all four support domains are infeasible. In the latter case, the full-power test is still available, since turn 3 showed that the centered fiber alone can miss a certificate.
