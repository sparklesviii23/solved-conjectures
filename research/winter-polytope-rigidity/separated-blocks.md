# Two vertex-disjoint expanding nonedges are necessary

Use Winter's Conjecture 1.2 with its fixed graph correspondence. P is the long-edge realization. Translate both marks to zero, with the Q mark interior. Write D_ij for the P squared distance less the Q squared distance, and δ_j=|p_j|²−|q_j|²≤0. No equality of ambient dimensions is needed.

**Block criterion.** Partition the labels as R and nonempty blocks B_1,...,B_k. Suppose every negative pair runs between different blocks, and the common hull graph has no edge between different blocks. Then the marked configurations are congruent. The vertices in a block need not form a clique. The second assumption concerns all cross-block edges, even ones with positive metric defect.

**Segment lemma.** In either realization, for any two distinct blocks and any points s,t in their respective convex hulls, [s,t] meets conv(R). To prove this, suppose they are disjoint. Strict separation places both s and t above every R vertex for a linear functional. Choose a level strictly between the two sides. After a small perturbation removing ties at vertices, the strict upper-level set of vertices contains one label in each chosen block and no R label. Its induced graph is connected: every included vertex has an increasing edge path to the unique maximum (the edge directions at a vertex generate its tangent cone). This contradicts the absence of edges between blocks. For k≥2, R cannot be empty by connectedness of the whole graph. The intersection may be at s or t for arbitrary means. When one or both are vertices those particular endpoints cannot belong to conv(R).

**Weight elimination.** Start with a probability vector of Q mean zero positive on all labels, possible by interiority. Keep all R weights positive. For two blocks with positive total mass, let s,t be their conditional weighted means. Choose c,d≥0, c+d=1, with cs+dt in conv(Q_R). Replace as much as possible of these two conditional distributions in proportions c,d by a distribution on R with the same mean. At least one block loses all its mass. Every block with mass left retains positive weight on *all* its labels, because its weights decrease proportionally. Zero c or d causes no division by zero: only subtract from blocks with positive coefficient. After at most k such replacements at most one block survives.

On the actual support there are no negative pairs. For these weights,

    0 ≤ Σ_{i<j} a_i a_j D_ij = Σ_i a_i δ_i − |Σ_i a_i p_i|² ≤ 0.

All supported pairs and radii agree, and both means vanish. Isometrically align the supported labelled points and the marks in a common ambient space. If no block survives, the support is R. If a block survives, it is R together with that entire block.

**Extension when a block survives.** Let it have mass b and P mean s conditional on that block. For an unaligned vertex j, the P segment lemma puts cs+d p_j in conv(P_R). Here c>0 since p_j is extreme. If d>0, add (bd/c)p_j to the zero-mean identity and divide by 1+bd/c. This puts t p_j in conv(P_R) for t=(bd/c)/(1+bd/c)>0. Every defect from j to R is nonnegative. Averaging these defects at this point gives

    0 ≤ δ_j−2t p_j·(p_j−q_j) = (1−t)δ_j−t|p_j−q_j|² ≤ 0.

Thus j is aligned in the existing embedding. If s lies outside conv(P_R), necessarily d>0, so this aligns every unaligned vertex.

If s belongs to conv(P_R), replace the entire surviving mass by a representation of s on R **in P**. The surviving block and R have already been aligned, hence this replacement has identical means in Q. It gives positive weights on every R label and zero mean in both spaces. Use the following last case. This step is needed even when both initial block means were strict convex combinations of extreme points.

**Extension from R alone.** For the positive centered R weights, Σ_i a_i D_ij=δ_j for every j, by direct expansion over i in R. Its terms are nonnegative. Thus every δ_j=0 and every D_ij with i in R vanishes. In L=span(P_R)=span(Q_R), the two orthogonal projections of each j coincide, and its two normal lengths are equal. For vertices j,l from distinct blocks, the segment lemma for these individual vertices gives an intersection with conv(R) in both realizations, with positive segment coefficients. Their normal components must point in opposite directions, or both vanish. In both spaces the squared distance is therefore the squared distance of the two projections plus the square of the sum of the two normal lengths. Hence D_jl=0 for all cross-block pairs. No negative pair remains anywhere. Applying the displayed variance identity to an original all-positive representation in Q proves congruence. This last argument does not assume that the individual normal directions are already aligned simultaneously.

**Consequence.** If the set of negative pairs contains no two disjoint pairs, it is empty, a star, or a triangle. Indeed after choosing two incident pairs uv,uw, a pair avoiding u must be vw to intersect both; any further pair must then lie in that triangle. For a star take the center as one block and all leaves as the other. For a triangle take three singleton blocks. The cross pairs in these partitions are nonedges. The criterion proves that every noncongruent counterexample needs two vertex-disjoint expanding nonedges. In the equal-data, two-interior-mark problem reversing P and Q also requires two vertex-disjoint contracting nonedges. The two matchings may share vertices.

## Checks on support domains and the remaining disjoint case

For a star the two maximal independent label sets are R with the center, and R with all leaves. The elimination above constructs a feasible representation on at least one of these domains for every interior y. Its proof uses only the hull graph until alignment. Thus the framework branch with both LPs infeasible is impossible. The case of a block mean in conv(R) shows why vertex extremality alone cannot justify strict coefficients for arbitrary block means.

For two disjoint negative pairs 12 and 34 the four domains omit one of 1,2 and one of 3,4. Their feasibility genuinely depends on the hull. In the four-dimensional seven-vertex Q in search_ladder.py at y=0, all four systems are feasible: the centered triangle has weights 1/3 each, and the first two coordinates force *zero* weights on the remaining tips in every domain. In the eight-dimensional square-pyramid construction of centered-obstruction.md at its specified interior y, all four LPs are infeasible. The first two coordinates require a_1=a_2 and a_3=a_4, while the six fixed apex weights sum to only 6/1000. Omitting one member of each pair forces all four tip weights to zero. These solve the four linear systems analytically in each control.

In a feasible domain with exactly one endpoint of each pair missing and every other label positive, a sufficient extension test is available. For either missing endpoint j with supported mate h, check in P whether [p_j,p_h] meets the convex hull of the aligned labels other than h. The single-pair ray calculation in support-propagation.md then aligns j, since every comparison to that hull is nonnegative. Once j is aligned, the ordinary nonedge intersection for the remaining missing endpoint can use every other label except its mate, including j with initially zero weight. The same calculation aligns the last endpoint. An intersection using an unaligned endpoint at the first step is not enough. Universal availability of that first step has not been proved.

## Full-fiber test

For any y and unrestricted x write r_i(x,y)=|x−p_i|²−|y−q_i|² (in untranslated coordinates). The maximal centered defect has the finite convex dual

    max_{a≥0, Σa=1, q(a)=y} (V_P(a)−V_Q(a))
       = min_{x,h} max_i [r_i(x,y) − h·(q_i−y)].

Indeed averaging at any feasible a gives the defect plus |x−p(a)|², proving weak duality. At a maximizing a* take x=p(a*). The first-order maximum condition for the concave differentiable centered objective on its weight fiber says that a* maximizes its linearization. Its coefficients equal r_i(x,y) up to a constant on the fiber (differentiate Σa_i(|p_i|²−|q_i−y|²)−|p(a)|²). The dual of this feasible bounded linear program gives an affine majorant on q_i, tight on the positive support, with value at y equal to the weighted residual. Its slope h and the chosen x attain equality. Setting h=0 instead retains the unrestricted power test from minimum-power.md. The rational ten-label example rechecked by check_center.py has centered optimum −67453973/450000000 but strictly positive unrestricted power everywhere. Thus an affine-majorant certificate of nonpositivity alone cannot give a radius witness.

The block theorem and dual are written arguments. The disjoint-pair controls and the fixed-pair procedure do not settle the full problem. Source for the target and combinatorial-equivalence case: [Winter, Conjecture 1.2 and Theorem 4.7](https://arxiv.org/pdf/2302.14194).
