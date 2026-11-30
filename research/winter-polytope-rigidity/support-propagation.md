# A counterexample needs at least two expanding nonedges

Fix the vertex correspondence. Put D_ij = |p_i−p_j|² − |q_i−q_j|². Assume the strong radius inequalities |p_i−x| ≤ |q_i−y| with y interior to Q and the matched edge inequalities D_ij ≥ 0. Then **if at most one unordered pair has D_ij < 0, the marked realizations are congruent**. The ambient dimensions may differ, and x need not be interior to P. Thus any counterexample to Winter's strong conjecture must expand at least two distinct nonedges under the same correspondence.

The source statement and its face-lattice special case are in [Martin Winter, Conjecture 1.2 and Theorem 4.7](https://arxiv.org/pdf/2302.14194). The argument here uses only that a putative exceptional pair is a nonedge in both hulls. It applies to the weak inequalities, including radius equality everywhere.

## Two propagation identities

Translate the marks to zero. Write δ_i=|p_i|²−|q_i|²≤0. Suppose weights a are positive on S with both means zero and equal second moments. Expanding the squares gives Σ_i a_i D_ij=δ_j for every j. On a support of active labels with δ_j=0 each row must therefore either vanish on S or have both signs there. In the latter case its negative entry is an expanding nonedge. These hypotheses hold for the centered maximizing weight at an interior local minimum H=0 in minimum-power.md. Indeed the minimizing comparison origin must equal its P mean by the averaged residual identity, and each positive-weight residual attains the maximum zero.

If S is isometric, place both ambient spaces in a common Euclidean space with the marks and S aligned. Such placement allows unused orthogonal dimensions. When D_ij≥0 for all i in S, the row identity forces δ_j=0 and every D_ij=0 on S. This determines the projection of j on span(S) and the length of its orthogonal component. Relative directions of two orthogonal components still need a constraint.

A stronger extension applies to a set of already aligned labels R, even if it does not surround the mark. If t p_j belongs to conv{p_i:i in R} for some 0<t≤1 and D_ij≥0 for every i in R, then p_j=q_j in the chosen alignment. Indeed average those defects with weights having mean t p_j. The result is

    0 ≤ δ_j − 2t p_j·(p_j−q_j)
      = (1−t)δ_j − t|p_j−q_j|² ≤ 0.

The strict condition t>0 matters. With t=0 the computation forces only radial equality.

## Removing the exceptional pair

For nonadjacent vertices u,v of any convex polytope, the segment [u,v] meets the convex hull of the other vertices. Otherwise strict separation of these two compact convex sets puts u and v above all others under a linear functional. Perturb slightly to make all vertex values distinct while preserving this ordering. The second-highest vertex has an incident edge of ascent: the incident edge directions generate its tangent cone, which contains the direction to the highest vertex. Hence the two highest vertices are adjacent, a contradiction. Neither segment endpoint belongs to the hull of the other vertices, so the intersection has strictly positive segment coefficients.

Choose barycentric coordinates of y positive on every Q label. They exist because one may subtract a small positive multiple of the mean of all vertices and renormalize, staying inside Q. For any probability weights a with Q mean y=0,

    Σ_{i<j} a_i a_j D_ij = Σ_i a_i δ_i − |Σ_i a_i p_i|² ≤ 0.

If all supported pairs have D_ij≥0, equality holds. Every supported pair then has zero defect, every supported radius is equal, and the P mean is x=0. Pairwise distances give a label-preserving isometry of the support's affine spans, carrying the weighted means to one another. This proves the theorem immediately when there is no negative pair.

Otherwise denote the unique negative pair by u,v and all remaining labels by R. It is a nonedge in both polytopes. In Q choose a point on [q_u,q_v] represented by weights on R. Subtract from the original positive weights as much of its two-endpoint representation as possible and add the identical amount of its R representation. Total mass and mean are preserved. All R labels remain positive and at least one endpoint weight becomes zero. The identity now aligns the entire remaining support with the marks at zero.

**One endpoint survives.** Name it u and let its surviving weight be b>0. In P choose c,d>0 with c+d=1 such that c p_u+d p_v lies in conv(P_R), using the nonedge property in P. The zero P mean gives 0=b p_u+Σ_{i in R} a_i p_i. Adding k p_v with k=bd/c to this identity and dividing by 1+k puts t p_v in conv(P_R) for t=k/(1+k)>0. Indeed b p_u+k p_v is (b/c) times the chosen point of that hull. All defects from v to R are nonnegative, so the extension identity forces p_v=q_v. This contradicts D_uv<0.

**Both endpoints disappear.** Now R alone has the two zero means and equal second moments. The row identity gives equal marked radii for u and v and equal distances to every R label, individually for each endpoint. Let L be the span of the aligned R vertices. Both realizations have the same projections of each endpoint onto L, by subtracting the squared distances from the equal squared radii. They also have the same respective orthogonal lengths h_u,h_v. In each realization the segment between the endpoints meets conv(R) in L with positive coefficients. Hence their orthogonal components are oppositely directed if nonzero, and if either vanishes both do. The squared distance between endpoints is therefore the squared distance of their projections plus (h_u+h_v)² in both realizations. This again contradicts D_uv<0. The argument includes lower-dimensional R and positive codimension in either ambient space.

## Independent check of the delicate equality case

One can recover the last distance without aligning the two orthogonal complements. Form the Gram matrix of the endpoint components normal to L. Its diagonal is (h_u²,h_v²) in both realizations. The positive-coefficient segment intersection gives this matrix a kernel vector (c,d) with c,d>0. Its off-diagonal entry is consequently −h_u h_v, also when both lengths vanish. Thus reflecting just one endpoint while fixing the anchors cannot preserve the nonedge property in both hulls if it changes the distance. This check pinpoints why an arbitrary graph embedding cannot replace the second convex hull. Directly expanding the extension identity also shows the required ray uses the P endpoint, for which the coefficient of the squared displacement is negative.

This proof covers any signs and equalities on the other pairs consistent with D_ij≥0. It makes no stationarity assumption on the marked point. For two or more expanding pairs the weight replacement on R can put positive mass at the endpoints of another expanding pair. The support identity then has no fixed sign. No general elimination argument is established here. All checks are written Euclidean arguments, without a numerical experiment or kernel verification.

### Why connectivity alone does not iterate the ray rule

For a control take P=Q in three dimensions. Put a triangle T with planar vertices (1,0),(0,1),(−1,−1) at height zero, its half-scale copy at height one, and a single apex (0,0,−1) below. The convex hull has triangular horizontal sections scaling from 0 to 1 to 1/2 on these three levels, linearly between levels. This follows from concavity of that scale function and the common section center. Its lower part is a pyramid and its upper part a triangular frustum. The change in slope gives genuine edges at the middle triangle. The apex and middle triangle form a clique spanning three-space; their equal weights give the interior mark (0,0,−1/4). They form a centered maximizing support of value zero since the pair is identical. Each upper vertex is adjacent to just one member of this support, its corresponding middle vertex, along a frustum edge. The ray from the mark to that upper vertex meets height zero at one tenth of the planar position of its middle neighbor, missing the neighbor itself. Thus the aligned-neighbor ray rule cannot add a first vertex from these graph edges, even with an interior mark, a full-dimensional starting clique and a connected hull graph. In the theorem the extra nonnegative *pair* defects and the common exceptional nonedge supply the stronger information. The control is congruent and poses no challenge to rigidity.

For equal matched data with both marks interior, interchange P and Q and apply the theorem again. Any noncongruent reconstruction pair of this kind needs at least two strictly expanding and at least two strictly contracting nonedges under the same correspondence, hence at least four nonedges with changed distance. This reverse application specifically uses interiority of the other mark.
