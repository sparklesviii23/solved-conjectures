# Linear-time local center search and universal vertices in all interval slices

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/logic/bucharest-wave2-imar-23-dragan-2023/report) · Partial result

## Abstract

In a connected $\alpha_1$-metric graph with $n$ vertices and $m$ edges, a central vertex minimizes eccentricity. Projection onto a clique and the structure of distance layers give a linear-time procedure for local improvement. The resulting global bound is $O((n+m)\sqrt{1+m})$. Additional conditions on interval slices give linear time in special cases. A uniform linear bound remains open.

## Introduction

### The problem

A central vertex minimizes the greatest distance to any other vertex. The proposed search uses the way shortest paths cross successive distance layers to narrow the candidates. The local search takes linear time, but a linear running time for the whole graph class remains open.

### Method

Eccentricity is determined by the farthest vertices. A move toward one of them can increase the distance to another. Clique projections restrict the candidates that must be checked before accepting a move.

## Question

[Dragan–Ducoffe, arXiv:2305.02545, end of §3.3, p. 29](https://arxiv.org/pdf/2305.02545#page=29) ask for an \(O(n+m)\) algorithm finding a central vertex in *every* finite connected unweighted undirected \(\alpha_1\)-metric graph, in adjacency lists. The metric assumption says that when \(v,w\) are adjacent, \(v\in I(u,w)\) and \(w\in I(v,x)\), then \(d(u,x)\ge d(u,v)+d(w,x)\). Here \(I\) denotes a shortest-path interval. The argument uses \(e(x)\) for eccentricity, \(F(x)\) for its farthest set, \(r\) for radius, and \(D(x,j)\) for a closed ball.

Two of the obstructions in §3.3 can be removed entirely. This gives linear time for the local improvement problem, linear center search in several cases, and \(O((n+m)\sqrt{1+m})\) in general. It does not yet give the requested general linear bound.

## Any proper clique projection has an ordinary gate

For a clique \(K\), let \(P(v)\) be the vertices of \(K\) closest to \(v\), and let \(d_K(v)=d(v,K)\). For \(v\notin K\), call \(g\) an ordinary gate if \(d_K(g)=1,\ d(v,g)=d_K(v)-1\), and \(P(g)=P(v)\).

If \(P(v)\ne K\), fix \(c\in K\setminus P(v)\). Then \(d(v,c)=d_K(v)+1\). Every element of \(P(v)\) is a nearest point of \(D(c,1)\) to \(v\). By [Corollary 13, p. 24](https://arxiv.org/pdf/2305.02545#page=24), \(v\) has a gate for this ball, i.e. a vertex \(g\) within distance one of the ball lying on \(v\)-geodesics to **all** its nearest points. Such a gate lies outside the ball unless the nearest point is unique, in which case one can simply use the first vertex toward \(v\) from that point. More explicitly, on the path from any nearest point to \(v\) the distance from the ball increases by one at every step. Thus an outside gate is adjacent to all of \(P(v)\), at distance \(d_K(v)-1\) from \(v\), and it cannot be in \(K\). The triangle inequality implies \(P(g)=P(v)\), proving the claim.

### Linear implementation

Compute distances from \(K\) by BFS. For each vertex \(w\) in layer one store \(A_w=N(w)\cap K\), its size and a representative \(a_w\in A_w\). For each \(u\) in layer two choose a predecessor \(w(u)\) maximizing \(|A_{w(u)}|\). Denote this chosen set by \(X(u)\). For any two predecessors \(w,w'\) of \(u\), either \(A_w,A_{w'}\) are disjoint or they are comparable. Indeed a common member and \(u\) would form an induced four-cycle with nonadjacent predecessors. For adjacent predecessors, incomparable sets would give an induced four-cycle with two exclusive members of \(K\). Induced four-cycles are excluded by convexity of balls (Theorem 5).

For every edge from layer two \(u\) to layer one \(w\), test \(a_w\in X(u)\). These are adjacency queries between \(a_w\) and \(w(u)\). Batch them by \(w(u)\) and mark each chosen vertex's neighbors once using timestamps. This costs \(O(n+m)\) total. If all tests for \(u\) pass, each \(A_w\) intersects \(X(u)\), hence is contained in it by maximality, and \(P(u)=X(u)\). If one fails, no predecessor's set covers \(P(u)\), since any such predecessor would have maximum size and that size would force \(X(u)=P(u)\). Therefore \(u\) has no ordinary gate and the preceding observation gives **\(P(u)=K\)**. It is possible to store every projection either by a single layer-one pointer or by a flag for all of \(K\).

Propagate these pointers and cardinalities outward. At layer \(j>2\), copy the record of a predecessor with maximum projection size. Indeed every predecessor's projection is contained in the current one and [Lemma 30, p. 24](https://arxiv.org/pdf/2305.02545#page=24) guarantees a distance-two gate. A shortest path through it supplies a predecessor realizing the whole projection. This proves correctness and linear time. With arbitrary integer counts of vertices (totals fitting a machine word), their incidence sums on the members of \(K\) now cost linear time too. Aggregate counts on pointers, distribute each layer-one total on its edges to \(K\) once, and add the common total of the full-set flags.

## Linear local improvement

The following replaces Lemma 34's \(O(m^{1.41})\) bound. At \(x\) with \(E=e(x)\ge3\), compute
\[
 K=\bigcap_{z\in F(x)}(N(x)\cap I(x,z)).
\]
For each \(z\) the projected neighbor set is given by the neighbors in \(N(x)\) of the ball gate for \(D(x,1)\), obtained by Corollary 13 and Lemma 31. Gates can also be found by propagating maximum layer-two predecessor counts along BFS, since an exact gate exists. Count farthest vertices at their gate and distribute once on incident edges. Each projected set is a clique by convexity of \(D(z,E-1)\) and \(x\) being outside, so \(K\) is a clique. A neighbor of smaller eccentricity must belong to \(K\). If it is empty, stop.

For nonempty \(K\), a vertex at distance at least \(E\) from it rules out any improvement. Vertices at distance at most \(E-2\) from it are within \(E-1\) of all of \(K\). For each vertex at distance \(E-1\), its projection is precisely the set of members that meet its constraint. The linear routine above finds whether some member meets all constraints and outputs one if so. For \(E=2\) check for a universal vertex by degree. For \(E\le1\) no improvement is possible.

This gives a linear-time central vertex when the diameter is \(2r-2\), using Theorem 2 to start within three of the optimum and Theorem 6 to exclude spurious local minima. In general it finds a local minimum \(x\), \(e(x)\le r+1\), in linear time. Substitute the local routine in the source's Theorem 8 algorithm (pp. 26–27), changing the degree threshold to \(\sqrt{1+m}\). The final low-degree step checks \(O(\sqrt{1+m})\) neighborhoods by the local routine. Earlier iterations each take \(O(n+m)\) and discard a distinct high-degree vertex, so there are \(O(\sqrt{1+m})\) of them by the sum of degrees. The threshold does not enter the correctness proof of Theorem 8. This yields the stated general improvement.

## Every interval slice has a universal vertex

This extends Lemma 35 to all \(\alpha_1\)-metric graphs. Fix endpoints \(y,z\) of distance \(d\) and write \(S_j=\{a:d(y,a)=j,d(a,z)=d-j\}\). Slices are convex by Theorem 5 since they are intersections of balls, and have diameter at most two by Lemma 2. In particular every common neighbor of two nonadjacent members is in the slice.

First, adjacent \(a,b\in S_j\) with \(j\ge1\) have a common predecessor in \(S_{j-1}\). For \(j=1\) take \(y\). Otherwise apply Lemma 20 to the edge to obtain \(u\) at distance \(j-2\) from \(y\) and at distance two from both \(a,b\). Each length-two path to \(a,b\) continues to a shortest \(y,z\) path. Its intermediate vertices \(p,q\in S_{j-1}\) coincide or are adjacent by convexity of \(D(z,d-j+1)\), which excludes \(u\). In the latter case the four-cycle \(a,p,q,b\) must have a chord. This proves the assertion.

Induct from \(S_0\). Let \(p\) be universal in \(S_{j-1}\) and \(A=N(p)\cap S_j\). This nonempty set is a clique by convexity of \(D(z,d-j)\), which excludes \(p\). For \(b\in S_j\setminus A\), set \(U_b=N(b)\cap A\). The following calculation verifies four facts.

1. \(U_b\ne\varnothing\). Take any \(a\in A\). If \(a,b\) are nonadjacent choose a common neighbor \(c\in S_j\). Let \(q\) be a common predecessor of \(b,c\). It cannot see \(a\), since its slice successors form a clique and \(a,b\) are nonadjacent. But \(q\sim p\) and \(a\sim p\). Thus \(p,c\) are common neighbors of nonadjacent \(a,q\), forcing \(p\sim c\) by exclusion of induced four-cycles.
2. For **every** predecessor \(q\in S_{j-1}\) of \(b\), \(N(q)\cap A=U_b\). One inclusion follows since successors of \(q\) form a clique. For \(a\in U_b\), the nonadjacent vertices \(p,b\) have common neighbors \(a,q\), forcing \(a\sim q\).
3. Adjacent outside vertices have equal \(U\)'s by their common predecessor and step 2. Any two outside vertices have intersecting \(U\)'s, since a common neighbor of nonadjacent ones is either in \(A\) or an outside vertex to which the equality applies.
4. For outside vertices \(b,b'\) choose predecessors \(q,q'\). They have a common successor by steps 2 and 3, hence coincide or are adjacent by convexity of \(D(y,j-1)\). Their neighbor sets in the clique \(A\) are comparable, since exclusive members would form an induced four-cycle with \(q,q'\). Thus all the nonempty \(U_b\)'s are nested.

Any member of the smallest \(U_b\) is universal in \(S_j\). If \(A=S_j\), any member of \(A\) works. This completes the induction. An actual universal vertex in a specified slice is found by two BFS runs and counting internal degrees.

## Remaining obstacle

If adjacent vertices \(u,v\) of eccentricity \(E=e(x)\) have incomparable farthest sets, take \(s\in F(u)\setminus F(v)\), \(t\in F(v)\setminus F(u)\). Then \(d(s,t)\ge2E-2\) by \(\alpha_1\). If strict, \(x\) is central. Otherwise all possible centers of eccentricity \(E-1\) lie in \(S_{E-1}(s,t)\), and a single linear local search at its universal vertex suffices. So this part of Theorem 9 now works without the triangle condition.

The missing step is forcing such a pair, or finding a better vertex, in a constant number of linear searches. The source's Lemma 36 uses a shared neighbor of adjacent local minima \(u,v\) toward a center \(z\) at distance two from both. The new slice result applies when those endpoints are on shortest paths between common poles, and does not imply the triangle condition for arbitrary \(u,v,z\). An induced five-cycle already invalidates that unconditional implication. A further problem is to analyze local minima with strictly nested farthest sets along several successive edges.

The accompanying small graph checker is for testing proposed additional hypotheses only. It is not needed for the proofs.

## References and supporting material

Feodor F. Dragan, Guillaume Ducoffe, *alpha_i-Metric Graphs: Radius, Diameter and all Eccentricities* (2023), [arXiv:2305.02545](https://arxiv.org/abs/2305.02545).

[Problem statement](../problem.md) · [Earlier material](../README.md)

[slice_graph.py](slice_graph.py)
