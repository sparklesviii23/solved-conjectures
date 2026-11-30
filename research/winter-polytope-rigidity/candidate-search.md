# Turn 6 candidate search and exact exclusions

The search follows the three rungs of research-framework.md. The fixed target is still open. Numerical objectives below are achieved squared residuals from local fits. The two exclusions below follow from written proofs independently of optimization.

## Source and combinatorial checks

Winter's Theorem 4.7 assumes that the given correspondence preserves the face lattice. Thus the obstruction needed is a mismatch under the specified labelling; abstract nonisomorphism of the two face lattices is more than is needed. In dimensions at most three graph correspondence suffices. A graph of a d-polytope contains a subdivision of K_(d+1), so a planar polytope graph cannot also realize dimension four or higher. These facts justify the lower dimension cutoff. [Winter, Section 4.4](https://arxiv.org/pdf/2302.14194) and [Grünbaum, *On the Facial Structure of Convex Polytopes*, Theorem 2](https://faculty.washington.edu/moishe/branko/BG52.Facial%20structure.pdf)

The proposed K7 graph is realizable on both sides. In P use the four points ±e1,±e2 and the three successive pyramid apices e3,e4,e5. In Q use ±e1,±e2 and e3,e4,−e3−e4. Q is the free sum of two origin-centered segments and an origin-centered triangle in complementary subspaces. Any cross-factor pair is exposed by summing independently exposing functionals normalized to maximum 1 on their factors; the triangle edges are exposed on that factor alone. The two omitted pairs meet the hull of the remaining labels at zero. This proves both graphs and ranks without floating-point hull tests. For the P configuration the same nonedges are the base square's diagonals, and pyramiding preserves the base edges and adds all apex edges.

The P affine dependence has a positive pair, a negative pair and three zero coefficients. For Q, kernel coefficients are constant on each of the three groups with values a,b,c satisfying 2a+2b+3c=0. A Gale diagram has row vectors (3,0),(0,3),(−2,−2) repeated 2,2,3 times respectively. The three rays positively span the plane. Merely giving the multiplicities without positive spanning would not guarantee the graph.

## Exact obstruction on the seven-vertex candidate

Suppose ab and cd are the only expanding pairs. All four cross defects are nonnegative. Give the first segment endpoint weights (1−s,s), and the second (1−t,t). With their two means denoted p_s,p_t in P and q_s,q_t in Q, the corresponding weighted sum of four cross defects is

    s(1−s) D_ab + t(1−t) D_cd + |p_s−p_t|² − |q_s−q_t|².

This is obtained by expanding the expected squared distance of two independent samples, one from each pair. If the P segments intersect, they meet with both parameters strictly between zero and one by extremality. The formula would then be strictly negative. Thus disjoint expanding pairs which have no expanding cross pair must have disjoint segments *in P*. Intersection in Q alone does not give this sign.

Consequently the dimension-5 square-pyramid candidate P cannot give a witness for any Q. Its missing pairs intersect in the quadrilateral base. Under the edge inequalities they cannot both expand, and the single-negative-pair theorem in support-propagation.md excludes the remainder under the radius constraints. This covers all dimension-5 realizations of K7 minus two disjoint edges: the homogenized vertex matrix has a one-dimensional kernel. Each sign occurs at least twice in a nonzero dependence, since every point is extreme. A pair is exposed unless its complement loses one of the two signs. Indeed an exposing slack vector, zero exactly on the pair and positive elsewhere, exists precisely when it is orthogonal to the dependence; it then lies in the row space of the homogenized matrix. The complement cannot consist wholly of zeros since a dependence supported on two distinct vertices is impossible. Thus each missing pair is an entire two-element sign class. Two missing pairs give both sign classes and the positive and negative parts of the dependence explicitly equate interior points of the two segments. This second proof verifies the crossing obstruction without assuming a square, symmetry or equal diagonal weights.

The K8 minus P3 graph is also excluded in both searched dimension combinations, by the star theorem in separated-blocks.md. Each possible negative pair is one of the two missing edges with their common endpoint.

## Numerical domain and results

Replay with `python3 search_ladder.py` in an environment with NumPy 2.5.5 and SciPy 1.18.1. The full numerical output is in ladder-search.txt. No numerical run is used as a certificate. The epigraph constraints compare every squared edge and include a separate maximum-residual bound for each label.

* The K7 pair uses the coordinates above. For K8, generator seed 602 draws 3,000 independent eight-point configurations in each of dimensions 4 and 5 by normalizing independent standard Gaussian vectors to the unit sphere. For each missing-edge pattern and dimension retain the first two passing hulls, using a lexicographic endpoint relabelling. No random dimension-5 three-missing-edge matching seed passed. A double pyramid over the three-dimensional cross-polytope supplies one explicit seed there. Same-dimensional seed pairs with identical labelled facets are skipped. Other face lattices, relabellings and orientations can remain unexplored.
* Each base matrix is centered and normalized to unit root-mean-square vertex norm. The least singular value must exceed 0.02 (the code accepts equality). For each edge an exposure LP with functional infinity norm ≤1 must achieve vertex gap >0.00001. On the missing pairs the numerical maximum must be below 0.00000001. Invertible positive diagonal rescaling preserves all faces and ranks. At the prescribed variable bounds the smallest coordinate scale on either side is at least sqrt(0.001), which gives corresponding positive rank and normalized exposure margins. The graph and dimension of the explicit K7 seeds are independently exact.
* Optimize over diagonal squared scales in [0.1,4] on P, fixing the first to 1 to set common scale, and [0.001,4] on Q. The P mark ranges over [−3,3] in each base coordinate before scaling. The Q mark is a convex combination with every weight ≥0.005. Single-start SLSQP optimizes these variables and epigraph height jointly, with weak edge inequalities, at most 250 iterations and stopping tolerance 1e−10. The final Q scale is reduced if necessary to repair numerical edge slack, with a relative 1e−12 cushion, and residuals are recomputed after weight normalization. Bound checks allow 1e−9 roundoff. These constraints limit the searched scales, marks, initial states and affine families.

| Graph | Dimensions P/Q | Fits with recomputed feasible edge constraints | Best epigraph height |
|---|---:|---:|---:|
| K7 minus 2K2 | 5/4 | 1 | 0.0000434964 |
| K8 minus P3 | 4/4 | 2 | 0.202064 |
| K8 minus P3 | 5/4 | 4 | 0.0706260 |
| K8 minus 2K2 | 4/4 | 2 | 0.201822 |
| K8 minus 2K2 | 5/4 | 4 | 0.106802 |
| K8 minus 3K2 | 4/4 | 2 | 0.103863 |
| K8 minus 3K2 | 5/4 | 2 | 0.0393369 |

No fit reached zero or a negative residual. The K7 fit's active edge multipliers are diagnostics of a bounded local optimization; the cross-defect identity above supplies an exact obstruction for the whole family. No global lower bound for the remaining K8 matching graphs follows from the reported values. The 4/4 and 5/4 searches on these graphs leave realizations beyond the chosen diagonal families open.

For Rungs 2 and 3 see separated-blocks.md for the star, triangle, distinct-pair projection tests and centered-fiber dual. The exact control replays are `python3 check_center.py` and `python3 check_circuit.py`. The previously derived fixed-pair decision method remains applicable to any recovered exact pair. No candidate required reconstruction or verification as a counterexample.
