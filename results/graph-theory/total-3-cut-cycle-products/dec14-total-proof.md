# Total 3-cut complexes of prisms over cycles

Written proof, 14 December 2026. This treats **k=3** in Question 7.1 of Anshu Agarwal, Biplab Basak, Utkarsh Dubey and Debolina Ghosh, *Total cut complexes of circular and Möbius ladders*, https://arxiv.org/pdf/2612.18071v1, §7.2. It does not settle the question for general k. No priority or external verification is asserted. All homology calculations below are integral.

## Result

For all n,m≥3 the total 3-cut complex of either product G = C_n □ K_m or C_n □ P_m has the homotopy type of a wedge of b copies of S^{mn−6}. Put ε_n=1 for n=4 or 5, and ε_n=0 otherwise. Write B(x)=x(x−1)/2.

* G = C_n □ K_m: if n=3, b=B(m−1). If n≥4, b=m²B(n)−mn(n−2)+B(n−1)−mε_n.
* G = C_n □ P_m: if n=3, b=4B(m−1). If n≥4, b=B(n(m−1)+2)−n(m−1)−mε_n.

In particular for C_n □ K_3 the multiplicities for n=3,4,5 are 1,30,48, and b=2n²+1 for every n≥6. A wedge of zero spheres here would mean a point.

## 1. A common computation

Let H be a simple connected triangle-free graph with v≥3 vertices and e edges. Let h₄,h₅ be its numbers of unoriented cycles of lengths 4,5 counted once each. Assume distinct 5-cycles share at most three vertices. Set G=H □ K_q with q≥1 and N=qv≥9. Then
    b=q²B(e)−qe(v−2)+B(v−1)−q(h₄+h₅)                                      (1)
is the multiplicity in a wedge of spheres S^{N−6} for the total 3-cut complex of G.

Indeed, if Δ is the complex with facets V(G) minus independent triples, its combinatorial Alexander dual X consists of the sets W of vertices for which G[W] contains no independent triple. Write D_u for the full simplex on the q vertices of column u∈V(H). Horizontal edges are the two-element sets E_{uv}^a={(u,a),(v,a)} with uv an edge of H and 1≤a≤q. Construct subcomplexes A⊆L⊆D⊆X:
* A consists of the sets supported on at most two columns.
* L adds to A each simplex on E_{uv}^a ∪ D_w for w≠u,v, where D_w in a vertex union denotes its vertex set.
* D adds every tetrahedron given by two disjoint horizontal edges on **different** edges of H.

These are subcomplexes of X, as each new simplex is covered by two cliques. To pass from D to X it remains to add one 4-simplex for each 5-cycle of H and each single color a, on its five vertices of color a.

To verify the last assertion, a set W in X has column support S with α(H[S])≤2. The graph H[S] is triangle-free, so each vertex has at most two neighbors. It also has at most two nonneighbors other than itself: among three nonneighbors some two would be nonadjacent, giving an independent triple with the original vertex. Thus |S|≤5, and in size five all degrees are two, giving C₅. For every edge of that C₅ some third support vertex is nonadjacent to both its endpoints. The selections on those two endpoints must therefore be singletons of the same color. This forces the asserted monochromatic five-set. Every one of its four-subsets is the union of disjoint horizontal edges, so the entire boundary is in D.

With four columns, the support graph is 2K₂, P₄ or C₄ by the degree bounds. In the first two cases both edges of a perfect matching have a spectator nonadjacent to both endpoints; hence each is monochromatic, as above. For C₄, denote the nonempty selected color sets by U_i in cyclic order. Write s(U)=U for a singleton and s(U)=∅ otherwise. For any induced three-vertex path in the support, the middle selection must be contained in the union of the singleton selections of the two ends. Otherwise a color at the middle can be avoided simultaneously at both ends. In C₄ if some U_i is not a singleton, its two neighbors must be distinct singletons by this rule. Applying the rule at those neighbors now puts both of them in s(U_{i+2}), impossible. Thus all columns are singletons and every color agrees with at least one neighbor. Either all agree or there are two adjacent equal pairs. Both give tetrahedra in D.

For three columns the support has at least one edge. An isolated vertex forces the other two columns to be matching singletons. For a path, use the middle-selection rule just proved. A singleton middle belongs to a monochromatic edge, so W is in L. Two middle colors force the two ends to be distinct singletons matching the two colors. This is a tetrahedron of D. The remaining cases are in A. This proves the classification.

## 2. Relative homology up to the tetrahedra

Projection of A to the column support gives the complete graph on v vertices, regarded as a one-dimensional complex. A section picks one fixed color in each column. Straight-line interpolation between the identity and this section composed with projection stays in A, so H₁(A) is free of rank B(v−1), with no higher homology.

Use oriented generators t_{uv,w}^a, with t_{vu,w}^a=−t_{uv,w}^a. This stands for the relative triangle [(u,a),(v,a),(w,b)] for any b. For fixed uv,a,w, the simplicial relative chains outside A in the added simplex are the ordered edge followed by a nonempty face of D_w. Removing an endpoint of the edge yields a face in A, so this is the ordinary simplicial chain complex of D_w shifted up by two degrees. In particular, all b give the same generator in degree two.

Different added simplices can overlap outside A only in a monochromatic triangle on a two-edge path u,v,w, common to exactly two pieces. To see this, a common face must use exactly those three columns, and must contain the two different proposed horizontal edges. Each edge's two columns are singletons in its own piece. Thus all columns are singletons, of the same color, and H is triangle-free. The only identifications are
    t_{uv,w}^a=t_{vw,u}^a                                                   (2)
for consecutive oriented edges, with the plus sign from cyclically rotating the three vertices. There are no identifications in higher chain degrees. These degree-two identifications introduce no extra degree-three homology: in the direct sum of the individual H₂ groups the differences being identified are linearly independent, since each individual edge-plus-spectator generator occurs in at most one such pair. Equivalently use the exact sequence with kernel free on these differences in chain degree two. Consequently H_*(L,A) is concentrated in degree two, free of rank
    q e(v−2)−q J,       J=Σ_{u∈V(H)} B(deg_H u).

Every added tetrahedron in D has all proper faces in L. For adjacent distinct base edges, only different colors give disjoint horizontal edges; these tetrahedra have two colors at their common column and belong to no earlier simplex. In fact a generating simplex of L requires singleton columns on a matching edge, whereas here the only two singleton columns are the nonadjacent ends. For disjoint base edges all q² color choices work and give four-column faces. Such a four-set can have two presentations only if two perfect matchings in its induced support use monochromatic horizontal edges. Their union is then a monochromatic 4-cycle. Conversely each monochromatic 4-cycle creates precisely one duplicate (there are only two perfect matchings since H is triangle-free). Thus H_*(D,L) is free in degree three only, of rank
    q² B(e)−q J−q h₄.

## 3. The integral relations

Let M=H₂(L,A)/im[H₃(D,L)→H₂(L,A)] = H₂(D,A). For an oriented horizontal-edge pair uv and rs whose colored edges are disjoint, the additional relation in M, by the alternating tetrahedron boundary, is
    t_{rs,v}^b−t_{rs,u}^b+t_{uv,s}^a−t_{uv,r}^a=0.                         (3)
Set a symbol to zero if its spectator is an endpoint. If two presentations give the same tetrahedron, (3) holds for each, even though the tetrahedron was counted only once.

For rs=vw and a≠b this gives t_{uv,w}^a=t_{vw,u}^b. Together with (2) it makes t_{uv,w} independent of the color whenever the spectator is adjacent to an endpoint. With uv fixed, if rs avoids u,v, subtract (3) with a changed and b fixed: differences between colors at spectators r and s are equal. Every component after removing u and v meets a neighbor of u or v by connectivity. Hence **all** generators in M are color-independent. For q=1 that conclusion is automatic, and (2) already supplies the adjacent-edge identity.

The boundary map M→H₁(A), followed by column projection, takes t_{uv,w} to the boundary of the formal triangle [u,v,w] in the complete graph. It is an isomorphism, as follows. Choose any spanning tree R of H.
* Eliminate an edge uv not in R. Move its spectator along a tree path until it is at a neighbor w of u or v in the tree, using (3) with a tree edge for each step and not crossing u or v. Only generators of tree edges are introduced. At the final step (2), with orientation adjusted, writes the remaining symbol using the incident tree edge and the opposite endpoint as spectator.
* For a leaf z of R with neighbor y, retain the v−2 symbols t_{zy,w} for w≠z,y. Any tree edge other than zy with spectator z reduces via (3) using zy to a symbol with spectator y and the retained symbols. If it meets y use (2) instead. The other symbols now lie in the smaller tree, so repeat.

The retained symbols map to an integral basis of the whole cycle group. At each leaf removal the new triangles are [z,y,w]; each has the edge zw with coefficient ±1 and no other such triangle or old triangle uses it. Subtract these triangles to eliminate all zw, w≠z,y, from a cycle. Then the coefficient at zy is forced to be zero by the cycle condition at z. This proves both generation and independence over the integers. Since the symbols generate M, the map is an isomorphism, not just an equality of rational dimensions.

By the exact sequences for (D,L,A) and (D,A), all reduced homology of D is therefore in degree three. In degree three it is the kernel of the map from the free tetrahedron group to H₂(L,A). This kernel is free of rank
    [q² B(e)−q J−q h₄]−[q e(v−2)−q J]+B(v−1).
Pass to X by attaching the q h₅ monochromatic 4-simplices from §1. In tetrahedron coordinates each boundary has coefficient ±1 at any of its five tetrahedra. By the hypothesis on 5-cycles no such tetrahedron belongs to any other boundary. Selecting one coordinate for each gives a left inverse, up to the chosen signs, to the attaching map into H₃(D). Thus no H₄ or torsion is introduced. The remaining H₃ is free of rank (1).

## 4. From the dual to homotopy

By combinatorial Alexander duality and the integral universal coefficient theorem,
    H̃_i(Δ;ℤ) ≅ H̃^{N−i−3}(X;ℤ)
is free of rank b in degree N−6 and zero otherwise. Every face of X has size ≤max(2q,q+2,5). Because N=qv≥9 and v≥3 this is strictly less than N−3 except possibly v=q=3. Thus Δ contains the full 2-skeleton and is simply connected in the strict case. For v=q=3 the only six-element faces of X are two full columns, so the only missing triangles in the full 2-skeleton of Δ are whole columns. Every one of their boundary loops fills by coning to a vertex in another column. The complete graph of edges, with these triangle boundaries null-homotopic, again makes Δ simply connected.

A simply connected finite complex whose reduced homology is free and concentrated in degree d≥2 is homotopy equivalent to a wedge of that many d-spheres. Indeed Hurewicz inductively gives vanishing lower homotopy and identifies π_d with H_d. A wedge map representing an integral basis is a homology equivalence of simply connected CW complexes, hence a homotopy equivalence by Whitehead's theorem. This proves (1).

## 5. Substitutions and the three-column rook case

For C_n □ K_m with n≥4 use H=C_n,q=m, giving the formula stated above. In particular at n=4 the monochromatic tetrahedron on the four columns has two presentations per color and is counted only once; at n=5 the q different 4-simplex boundaries have disjoint tetrahedron supports.

For C_n □ P_m with n≥4 take H=C_n □ P_m itself and q=1. Here v=nm, e=n(2m−1), and
    h₄=n(m−1)+m[n=4],     h₅=m[n=5].
Indeed a mixed 4-cycle must have two steps in each coordinate, and is a unit square. In a mixed 5-cycle the number of path steps is positive and even, leaving one or three steps projecting to a closed walk in C_n, impossible. The only possible 5-cycles are individual layers at n=5, hence disjoint. The graph is triangle-free. With q=1, the first three terms of (1) simplify to B(e−v+2). For n=3 use C₃=K₃, H=P_m, q=3 in (1), obtaining 4B(m−1).

Finally C₃ □ K_m is the 3-by-m rook graph. Here a set in X is a zero-one board with no matching of three cells. By Hall's theorem this is equivalent to coverage by two rows, two columns, or a row and a column: the possible failures are an empty row, two rows supported in a common single column, or at most two used columns overall.

Let Z consist of faces supported in at most two rows or at most two columns. Each mixed cross simplex meets Z in a cone on its center: appending the center preserves the condition if both arms are represented, and a set in just one arm stays in a single row or column. Two distinct crosses intersect only inside Z (a common row, a common column, or at most two cells). Adding all cross simplices thus preserves homotopy.

View points in |Z| as probability distributions on the board. Taking row and column marginals and returning their product gives a deformation retraction by straight-line interpolation: support stays in the same occupied rows and columns. The product locus is homeomorphic to
    (∂Δ² × Δ^{m−1}) ∪ (Δ² × L_m),
where L_m is the complete graph on m vertices as a one-dimensional subcomplex. In the pair of the full product and this union, the relative cellular chains are those of (Δ^{m−1},L_m) shifted up two degrees by the top open cell of Δ². Both full simplices and their product are contractible. The two relative homology exact sequences thus give H̃_i(X)=H̃_{i−2}(L_m), free of rank B(m−1) in degree three only. For m≥4 the largest possible face of X has size 2m<3m−3, so the previous Alexander duality and simple-connectivity argument applies. For m=3 the missing triangles are exactly rows and columns: each boundary fills by coning to any off-line cell, as none of those three new triangles is a whole row or column. This completes the k=3 proof.
