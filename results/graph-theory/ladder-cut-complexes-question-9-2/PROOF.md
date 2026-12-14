# The remaining cut complexes in Question 9.2

Source: Anshu Agarwal, Biplab Basak, Utkarsh Dubey and Debolina Ghosh, [The k-cut complexes of circular and Möbius ladders](https://arxiv.org/abs/2612.16996), §9.2. The arguments below answer both parts for n≥5.

For G=G_n^t, put k=2n−4 and let β=β_k(G) as in the source.
- If G is nonbipartite, Δ_k(G) is homotopy equivalent to a wedge of β copies of S³.
- If G is bipartite, Δ_k(G) is homotopy equivalent to S² wedged with β+1 copies of S³.
- The (2n−3)-cut complex is two disjoint circles in the bipartite case and one circle in the nonbipartite case.

## 1. Four-cut facets and simple connectivity

Use coordinates in which the graph B consists of the rungs and the two diagonals of every square of G. Call those diagonals the rails of B. A change of row coordinate at alternate columns makes the B rail matchings preserve rows except at the wrap, where the row flip is μ=n+t mod 2. Thus μ=0 exactly when G is bipartite. An original rail of G is complementary to the B rail on each link.

Write X=Δ_(2n−4). A tetrahedral facet is a set of four deleted vertices that disconnects G. It has at least one of the following forms:

(A) N(v) ∪ {w}, where w is different from v and is not in N(v).
(B) A union of two B edges with disjoint column supports, except that two neighboring rungs do not qualify.

To prove this, if there are two empty columns after deletion, precisely nonconsecutive empty columns disconnect. If there is one empty column, the cyclic list of nonempty columns becomes a path. There is a disconnection exactly when the two remaining single columns are adjacent and their survivors do not match by a G rail. Their two deleted vertices are paired by a B rail. With no empty column, the four single columns must create at least two links without a surviving G rail. Two such links sharing a column isolate its remaining vertex (A); if they have disjoint column supports, they give (B). These also prove sufficiency. Every nonempty column is connected internally, so counting links suffices in each argument.

Every triangle containing a B edge is a face. For a rung plus a third vertex in a nonadjacent column, add the other vertex of that column; if its column is adjacent, add its B rail neighbor extending away from the rung. For a B rail, its endpoints have two common G neighbors. Choose one different from the third vertex, then use a tetrahedron of type (A). The graph B is connected. In a complex containing every triangle with a spanning-tree edge, any edge can be homotoped to its spanning-tree path, by repeatedly taking a triangle with the next tree edge. The 1-skeleton here is complete: for any two vertices, extend the pair using a B neighbor of one that differs from the other. Thus X is simply connected.

## 2. The local generators of H²

Take an arbitrary abelian coefficient group M and an alternating 2-cocycle c on X. For directed B edges e=(u,v) and f=(x,y), define the symmetric bilinear expression

    T(e,f) = c(u,v,y)-c(u,v,x) + c(x,y,v)-c(x,y,u).

Set terms with repeated vertices to zero. This vanishes if the edges intersect. For disjoint edges it is the coboundary on the oriented tetrahedron [u,v,x,y]. Hence it is zero for all actual four-cuts. The only possible nonzero values are on square tetrahedra S_i (the two consecutive rungs, or the two B rails on the same link) and two zigzags P_i^0,P_i^1 at each middle column i (two B rails on consecutive links using opposite vertices in that middle column). This list is exhaustive: a rung and a disjoint B edge cannot share a column; and two disjoint B rails can share columns only on the same link or on consecutive links. The zigzags and squares are not of type (A); the endpoints of a zigzag are in opposite B rows, and square vertices span only two columns.

Two elementary identities are useful. For any oriented B cycles C,H, T(C,H)=0 by telescoping in both variables. Also if a directed cycle has edges e₁,…,e_m in cyclic order, then Σ_(i<j) T(e_i,e_j)=0 without any division by two: for a fixed e_i, collect all terms c(e_i,v_(j+1))−c(e_i,v_j) with j≠i. The sum is zero because the omitted term already vanishes. This identity works in all coefficient groups.

Normalize the row labels on the columns being discussed and write x_i,y_i for row 0,1. Let r_i direct the rung x_i→y_i and a_i,b_i direct the two B rails forward, in rows 0,1. The square 1-cycle is C_i=r_i+b_i−r_(i+1)−a_i. The symbols S_i,P_i^0,P_i^1 denote c's tetrahedron coboundaries with ordered vertex lists

    S_i = [x_i,y_i,x_(i+1),y_(i+1)],
    P_i^0 = [x_(i−1),x_i,y_i,y_(i+1)],
    P_i^1 = [y_(i−1),x_i,y_i,x_(i+1)].

The pair C_(i−1),C_(i+1) has only one potentially nonzero term: the adjacent rungs r_i and r_(i+1), yielding −S_i. Thus S_i=0. This computation uses four consecutive distinct columns; n≥5 ensures the first and fourth are not neighbors. The pair C_(i−1),C_i has value S_(i−1)+S_i−P_i^0+P_i^1, so P_i^0=P_i^1. These identities use only local normalization and are valid across the seam.

If μ=1, begin at either row of column i and follow one full round of B rails, then the rung at i to close. In its unordered sum of pairs the only possibly nonzero term is the zigzag at i, since the incoming and outgoing rails there use opposite row vertices. Hence P_i^0=P_i^1=0 for each i. If μ=0, use global B rows and pair C_i with the forward row-0 rail cycle. The possible terms, after S=0, are P_i^0−P_(i+1)^1. Thus all P values are a single parameter P.

If all T values vanish, c is a coboundary. Here are details valid even with 2-torsion coefficients. Fix a spanning tree S of B, with oriented path Q_u from a root o to u. Put a(u,v)=Σ_(e∈Q_u)c(e,v)−Σ_(e∈Q_u)c(e,o). Then a(u,v)+a(v,u)=T(Q_u,Q_v)=0. The diagonal a(u,u) is also zero: it is the sum of T(e_i,e_j) over ordered index pairs i<j of Q_u, by exactly the same telescoping with endpoints o and u. Therefore a is a 1-cochain on the complete graph. For a tree edge e=(u,w), the difference a(w,v)−a(u,v) equals c(e,v)−c(e,o), and a(u,w)=c(e,o) by taking v=u and using alternation. Hence c−da vanishes on triangles using tree edges. Its T still vanishes, and for any B edge e, the value (c−da)(e,v) is constant along tree edges and zero at its own endpoints. So c−da vanishes on every triangle containing a B edge. Any other triangle lies in a tetrahedron of type (A) whose other three triangles contain a B edge: N(v) is a length-two B rail path, and the missing triangle consists of its endpoints and the fourth vertex. The cocycle equation kills that remaining value. This proves injectivity of [c]→P for μ=0 and H²(X;M)=0 for μ=1.

## 3. An integral cocycle with P=1 when μ=0

For a triangle containing an oriented B edge e=(u,v), prescribe c(u,v,w) as follows: zero for a rung, zero for a B rail in row 1, and for a forward B rail in row 0, 1 if w's column is neither endpoint column and 0 otherwise. Reverse orientation negates the value. The definitions agree on triangles with two B edges: a rail and a rung give zero, and two consecutive row-0 rails give the same oriented value.

For each type (A) tetrahedron with N(v)={l,m,r} in forward B rail order, require
    c(l,r,w)=c(l,m,w)+c(m,r,w)−c(l,m,r).
This extends the first prescription consistently. In row 1 every such value is zero. In row 0 on the ordered shortcut l→r, it is zero when w is in an endpoint column, −1 when w is the path middle m, and +1 when w is outside the three columns. The opposite vertex in the middle column is the excluded v, so it requires no value. These agree with an existing B edge: a rung uses an endpoint column, and a rail meeting the shortcut is either the step through the middle or the step extending past an endpoint. If a triangle can be prescribed by two shortcuts, they are in the same row and occur in cyclic order along that row (successive forward two-column steps); the orientations give the same value. This includes the wrap cases for n=5 and n=6.

This defines an alternating cocycle: type (A) holds by construction; for type (B), inspect the differences of c(e,w) as w moves one step along a B edge. Rungs give zero, pairs in the same row cancel, and pairs in different rows have zero unless the two links are consecutive. The latter gives +1 for (a_(i−1),b_i) and −1 for (b_(i−1),a_i) and is precisely the excluded zigzag. Thus P=1. Multiplying this cocycle by any element of M proves H²(X;M)≅M when μ=0, and H²(X;M)=0 when μ=1.

## 4. Homotopy and multiplicities

Since X is simply connected, universal coefficients give H²(X;M)≅Hom(H₂(X;ℤ),M). The preceding calculation for ℤ and for all prime fields determines H₂: one free generator in the bipartite case, zero in the nonbipartite case, and no torsion. H₃ is free because it is a subgroup of the free 3-chain group. For a finite simply connected 3-dimensional complex with torsion-free H₂, the homotopy type is a wedge of 2- and 3-spheres: the 2-skeleton is simply connected, hence equivalent to a wedge of 2-spheres by Hurewicz and homological Whitehead, and the attaching maps of the 3-cells are determined by their integer degree matrix. Smith form cancels the unit entries. The source's Alexander dual Euler characteristic formula (Lemma 3.7) gives reduced χ(X)=−β. Consequently the 3-sphere counts are β+1 and β as stated.

## 5. Neighborhood complex

By §9.2 of the source, the (2n−3)-cut complex has facets N(v). Each is a length-two B rail path on three consecutive columns. Its endpoint edge occurs in no other such triangle: the sole possible middle column is forced (n≥5) and the two rail matchings force its row. Collapse each triangle along this free edge. What remains is the B rail graph, which is two cycles when μ=0 and one cycle when μ=1.

## Exact replay (illustration, not part of proof)

Independent code enumerated 797,296 four-subsets for both ladder types at 5≤n≤20, compared the facet formula with connectivity, and checked the integral cocycle on 18,640 bipartite tetrahedra, including P=1 at every column. Earlier independent finite checks compared 106,240 three-vertex cuts with N(v) and replayed all free collapses. Both proofs are symbolic for all n≥5, not extrapolated from these tests. The companion Lean file checks supporting lemmas. It does not formalize the classification. No priority claim is made.
