# An interior point covered only by balls with other centers

Use the ball criterion of origin-cover.md. For probability weights a, write m_R for their mean in realization R and V_R for their variance. The signed squared radius is S = V_P − V_Q. Power at y is S − |m_Q−y|². We construct a pair where a single ball strictly covers Q but even the maximum of S subject to m_Q=y is negative at a specified interior y. We allow every probability vector, including ones supported on every vertex.

## Coordinates and hull graphs

Use ten labels in the order A+, A−, B+, B−, A1, A2, A3, B1, B2, B3. In three-space take a triangular bipyramid with tips (0,0,±1/10) and equatorial triangle (2,0,0), (0,2,0), (−2,−2,0). Its equatorial triangle contains the origin in its relative interior. Its boundary consists of the six triangles formed by coning each equatorial edge to each tip. Thus the only missing vertex pair in its graph is the pair of tips.

Take P in seven-space with coordinates (t,u,v) of block sizes 1,3,3. Place copy A at (−1/2,u,0) and copy B at (1/2,0,v). Their hull is their join. Indeed the factors occupy affinely independent flats, and exposing functionals on the two copies can be assigned independently, using t to adjust their relative constants. This preserves the edges of each factor and exposes every cross pair. The dimension is 7.

In eight-space put Q's tips at ±(2/3)e_1 and ±(2/3)e_2, respectively. Put its last six vertices at e_j/10 in label order, j=3,...,8. The first four form a square. Each remaining point is a pyramid apex outside the affine span of all previous points. Thus dim(Q)=8 and its only missing pairs are A+A− and B+B−, exactly as in P.

Every Q edge has squared length at most 8/9. In P all cross edges have squared length at least 1 by the t coordinate, and all within-factor edges have squared length at least 4 by the equatorial coordinates. All 43 edges strictly contract. Both nonedges expand from length 1/5 to 4/3. These checks use the hull graphs rather than a prescribed graph embedded on the vertices.

## Exact centered optimum

Take y to have first two coordinates zero and remaining six coordinates 1/10000. Write b=1/1000 and s=1−6b. For a mean equal to y in Q the six apex weights must each be b. The first four weights sum to s, with equal weights in each opposite pair. In particular assigning s/4 to each of the four tips gives a strictly positive representation, so y is interior.

For all these representations the second moment in P is constant. The tips have squared norm 1/4+1/100. The other six have squared norms 1/4 plus 4,4,8 in each copy. The Q variance is constant too. Hence

    V_P ≤ s(1/4+1/100) + b(6/4+32),
    V_Q = s(4/9) + 6b/100 − 6/10000².

The upper bound is attained with four equal tip weights. The opposite tips cancel, each equatorial triangle sums to zero, and the two copies have equal total mass, so m_P=0. Subtraction gives the exact maximum −67453973/450000000. In particular a certificate fails even if all ten labels may be used.

## A strict certificate with another center

Give weights 1/2 to A1 and A2. Their squared distance is 8 in P and 1/50 in Q. The resulting squared radius is (8−1/50)/4=399/200. Its center is c=(e_3+e_4)/20. The maximum of |q−c|² on Q occurs at a vertex by convexity. The four square vertices give 4/9+1/200, whereas all six other values are at most 3/200. Hence the minimum power on the entire closed polytope is 1391/900. This independently certifies strict coverage even on the boundary. The positive power forbids every comparison origin at y by the weighted squared-distance identity of origin-cover.md.

## Scope and replay

The obstruction concerns the stronger proposed proof requirement that the covering center coincide with the tested point. It applies even with strict edge contractions and arbitrary barycentric support. The graphs are isomorphic and the dimensions differ, as permitted by the published conjecture. No counterexample to rigidity follows. For the original quantifiers and the face-lattice special case see [Winter, Conjecture 1.2 and Theorem 4.7](https://arxiv.org/pdf/2302.14194). The join and pyramid pair does not meet the latter theorem's face-lattice hypothesis.

Run `python3 check_center.py` for the rational replay over all 45 unordered pairs. It checks the two second moments at the optimizing weights and the power at every Q vertex. The argument that these values bound all weights and points is the written proof above. No formal kernel verification was performed.
