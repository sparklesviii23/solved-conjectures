# Counterexample to the all-orders statement

Take the connected simple graph K₃. Its three edges meet pairwise, so its line graph is K₃ and its Wiener index is 3.

The survey constructs D_c(a,b) with two disjoint cliques and a connecting path. Both clique sizes must be positive because the construction chooses a vertex in each. The path contributes c internal vertices and the total order is a+b+c. Take c≥1 as in the explicit path construction, or even allow c=0 to connect the cliques by a single edge. Keeping clique size 2 in the enumeration is harmless. [Survey, §§9–10, definition and Conjecture 69](https://arxiv.org/pdf/2303.11405#page=25)

At order 3, the only parameters (a,b,c) are (1,1,1), (1,2,0) and (2,1,0). Each gives P₃, whose line graph is K₂ with Wiener index 1. Thus every eligible dumbbell loses to the same connected competitor. In fact P₃ and K₃ exhaust the connected simple graphs of order 3 up to isomorphism.

Conjecture 69 has no sufficiently-large-order qualifier. The witness addresses this quantifier. Counting K₃ itself as a dumbbell would require a different construction, since every path joining the two disjoint cliques supplies a bridge and K₃ has none.

## Independent bridge argument

Every edge of the path between the two disjoint cliques is a bridge. At order 3, any connected graph containing a bridge has exactly two edges. Indeed, connectivity requires at least two, and the unique three-edge graph is a triangle in which deleting any edge preserves connectivity. The two surviving edges meet, so the line graph has just one unordered pair at distance 1. This proves the separation from the triangle without parameterizing the dumbbells.

The independent finite check uses distances in the original graph. For distinct edges e,f their line-graph distance is 1 plus the minimum distance between an endpoint of e and an endpoint of f. A shortest endpoint path, with e and f appended, gives the upper bound. Conversely, the shared endpoints along a shortest line-graph path of length k give a walk of length at most k−1 between suitable endpoints of e and f. The two inequalities give equality.

## Decomposition across a bridge

Write S(H)=W(L(H)), taking the empty edge-pair sum as zero. Suppose a bridge xy joins connected sides A and B with m and n internal edges. In A put U equal to the sum, over internal edges e, of the minimum distance from x to an endpoint of e. Define V on B using y. Then

    S(G) = S(A)+S(B)+(n+1)U+(m+1)V+2mn+m+n.

In the line graph the bridge vertex separates the two sets of internal edges. An edge at endpoint distance h from its attachment has line distance h+1 to the bridge. Each cross pair contributes the sum of its two distances to the bridge. Pairs within one side keep their original distance because an excursion across the bridge must return through it. Counting also the pairs containing the bridge gives the identity. Both sides have strictly fewer vertices than G, including when one is a singleton.

For a dumbbell put t=c+1, the number of connecting edges. Let M=binom(a,2), N=binom(b,2), U=binom(a−1,2), V=binom(b−1,2). Within a clique, only edges missing the attachment vertex contribute to its endpoint-distance sum, each by 1. Writing C(s)=S(K_s), the resulting contributions to S(D) are

| Edge pair | Total distance |
|---|---:|
| Inside the same clique | C(a)+C(b) |
| Both on the path | binom(t+1,3) |
| One in a clique and one on the path | (M+N)binom(t+1,2)+t(U+V) |
| In opposite cliques | MN(t+1)+NU+MV |

Indeed the j-th path edge, counted from a clique, has distance j+h from an edge in that clique. Edges in opposite cliques have distance t+1 plus their two endpoint distances. The path edges induce a path on t vertices. These counts include t=1 and singleton cliques.
