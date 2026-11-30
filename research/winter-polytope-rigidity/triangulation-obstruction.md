# Barycentric certificates supported on a simplex can miss an interior point

## The criterion

Fix the labelled pair of polytopes in Winter's Conjecture 1.2. Write e = dim(Q), with Q the short-edge polytope, and put D_ij = |p_i − p_j|² − |q_i − q_j|². For weights a with mean y in Q the signed squared radius of the ball from origin-cover.md is

    S(a) = sum over i<j of a_i a_j D_ij.

This follows by expanding the two variances. For a vertex triangulation, take the unique simplex whose relative interior contains y. Its barycentric weights are positive on exactly its vertices. If every pair there has nonnegative defect, these weights certify coverage precisely when at least one pair there has positive defect. Applied on every stratum meeting int(Q), this suffices for the strong conjecture on the fixed pair. A full-dimensional cell test alone omits lower-dimensional interior strata. With mixed signs one must test the sum itself.

Without the simplex-support restriction, whenever all pair defects are nonnegative and some defect is positive, the entire interior is covered. Each interior y admits a representation assigning positive weight to every vertex. Indeed, for the vertex average b take a small positive t so that (y−tb)/(1−t) still lies in Q, then mix any representation of that point with the uniform representation of b. The resulting S(a) is positive.

## Obstruction in the graph-only setting

In four dimensions take q_1,...,q_4 to be the standard basis. Set q_5=−q_1−q_2 and q_6=−q_3−q_4. Q is their convex hull. View these coordinates in the horizontal four-space of five-space, and keep every vertex except the fifth fixed to construct P. Set

    p_5 = (−1/4, −1/4, 3/4, 3/4, 3/2).

Q is the convex hull of two centered triangles in complementary coordinate planes. Each edge of either triangle is exposed by a linear functional equal to 1 on that edge, smaller on the third vertex and zero on the other plane. For a pair from different triangles choose a functional on each plane with unique maximum 1 at the chosen vertex, then add them. This exposes the cross pair. Thus the hull graph is K_6. The four basis vertices span affinely the hyperplane with coordinate sum 1 in four-space. The sixth has coordinate sum −2, and the moved fifth has nonzero fifth coordinate. Hence P is a five-simplex with the same graph. The dimensions already exclude congruence.

Unscaled, the sole nonzero squared defect is D_56 = 9/2. For a direct check, write h=p_5−q_5=(3/4,3/4,3/4,3/4,3/2). Its squared norm is 9/2. The defect for the pair (5,k) is |h|²+2h·(q_5−q_k). The dot product is −9/4 for k=1,2,3,4 and zero for k=6. This calculation independently checks the integer replay in check_circuit.py. Every interior point is therefore covered by the preceding positive-weights argument.

Take y=(1/8,1/8,1/8,1/8). A positive representation has weights (5,5,5,5,2,2)/24, proving interiority since Q is full-dimensional. Every representation of y has

    a_1 = a_2 = 1/8 + a_5,     a_3 = a_4 = 1/8 + a_6.

Hence all four basis labels are mandatory. Positive S(a) requires both 5 and 6 as well. All six labels are necessary for a ball *centered at y* to certify y. The positive representation gives S(a)=1/32. Any simplex of Q uses at most five labels, so no choice of triangulation, even one depending on y, supplies the required barycentric certificate. The argument includes y lying on an internal face. Geometrically, the tetrahedron of four basis vertices is an exposed facet. Any incident four-simplex can use at most one of 5 and 6.

## Scope and replay

This refutes the proposed necessity of the simplex criterion for the published graph-only conjecture. The example is admissible as an edge comparison and satisfies strict origin coverage, so it supplies no counterexample to Winter. It uses unequal dimensions. It leaves open whether such a triangulation always exists under additional same-dimensional hypotheses. The sparse bound in origin-cover.md is dim(P)+1 and allows centers other than y. Here dim(P)+1=6.

Run `python3 check_circuit.py` to check all 15 labelled pairs, the separating coordinate sums and a positive representation with integer arithmetic. The arguments about graphs and all possible supports above are written proofs. For the target quantifiers and existing face-lattice theorem see Martin Winter, *Rigidity, Tensegrity, and Reconstruction of Polytopes Under Metric Constraints*, Conjecture 1.2 and Theorem 4.7. [Paper](https://arxiv.org/pdf/2302.14194)
