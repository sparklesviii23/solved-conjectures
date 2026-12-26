# A 2-Leray counterexample for ideals and a counterexample to the depth comparison

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/commutative-algebra/bucharest-wave2-imar-14-ichim-2014/report) · Proposed counterexample

## Abstract

A squarefree ideal in seventy variables has projective dimension two and Stanley projective dimension three in the proposed construction. Its associated complex is $2$-Leray. Face counts, boundary ranks and links give finite checks on the construction. A second example addresses the comparison of depths. Together the examples contradict parts (1) and (3) of the stated lattice conjecture.

## Introduction

### The problem

Two measures of the complexity of a monomial ideal need not occur in the predicted order. A squarefree construction has projective dimension two and Stanley projective dimension three. A separate example addresses the proposed comparison of depths, with finite checks for the combinatorial data.

### Method

A bound on projective dimension can be checked by homology of induced subcomplexes. Stanley projective dimension is constrained by disjoint interval partitions. The construction makes the homology bound hold while obstructing the required partitions.

## Statement

[Ichim, Katthän and Moyano-Fernández, Conjecture 6.2](https://arxiv.org/pdf/1405.3602#page=22) asks for three inequalities for every finite atomistic lattice, using projective and Stanley projective dimensions of the ideal and quotient. The two requested parts, (1) and (3), are both false. For (1) the new construction below gives a squarefree ideal with
\[
           \operatorname{pdim} I=2,\qquad
           \operatorname{spdim} I=3
\]
over **every** field. Equivalently, its depth is 68 and its Stanley depth is 67 in 70 variables. For (3) this paper gives an independent verification of the ten-variable example from the [prior investigation](background-540-research.md). Part (2) was disproved by [Duval, Goeckner, Klivans and Martin](https://arxiv.org/abs/1504.04279). Their Remark 3.6 inspired the six-color complex here.

The counterexample to (1) uses a family of copies with different sets of shared vertices. This is important because the relative example in that remark does not have the induced subcomplex needed for ordinary gluing. A direct intersection calculation keeps all induced homology in degrees below two, while the number of copies exceeds the supply of shared faces required by an interval partition.

## 1. The ideal attached to a complex

For a complex \(\mathcal K\) on a vertex set \(V\) of size \(N\), let \(S=K[x_v:v\in V]\), and use
\[
 I(\mathcal K)=(x^{V\setminus F}: F\text{ a facet of }\mathcal K),
 \qquad x^U=\prod_{v\in U}x_v.
\]
The argument uses the following elementary dictionary.

* \(\operatorname{spdim} I(\mathcal K)\) is the smallest \(d\) such that \(\mathcal K\) has a partition into inclusion intervals \([B,T]\) with \(|B|\le d\). Indeed, squarefree supports in the ideal are the complements of the faces. In a multigraded Stanley decomposition, intersect each Stanley space with the squarefree monomials. Each nonempty intersection is an interval whose top contains at least the number of free variables. Conversely, an interval \([U,W]\) of supports gives the Stanley space \(x^U K[x_v:v\in W]\), taking all positive powers on \(U\) and arbitrary powers on the other allowed variables. These spaces partition all monomials in the ideal. Complementing the support intervals gives the assertion because \(\operatorname{spdim}=N-\operatorname{sdepth}\).
* If \(\mathcal K\) is 2-Leray, meaning \(\widetilde H_i(\mathcal K|_W;K)=0\) for \(i\ge2\) and all \(W\subseteq V\), then \(\operatorname{pdim} I(\mathcal K)\le2\). For completeness, a vertex link in a 2-Leray complex is again 2-Leray. On any restriction to \(W\) away from that vertex, apply Mayer–Vietoris to the union of the deletion on \(W\) and the star in the restriction to \(W\) plus the vertex. Their intersection is the restricted link, whose homology in degrees \(i\ge2\) vanishes by exactness. Iterate to get the same conclusion for all links. Now compute Tor by the Koszul complex. In squarefree multidegree with support \(U\), its allowed exterior labels are \(J\subseteq U\) with \(x^{U\setminus J}\in I(\mathcal K)\), equivalently \((V\setminus U)\cup J\in\mathcal K\). Thus the complex is zero if \(V\setminus U\) is a nonface and otherwise is the augmented simplicial chain complex of its link, shifted by one. In nonsquarefree degree a coordinate of exponent at least two makes the exterior-label complex a cone whenever nonempty, since subtracting one there does not change support. Hence all Tor groups of index greater than two vanish.

This proof of the dictionary works over any field.

## 2. The six colors

A string of digits denotes the corresponding set. Let \(\Delta\) have colors \(1,4,5,7,8,9\) and the following six facets:
\[
          5789,\quad4579,\quad4578,\quad1789,\quad1589,\quad1458.
\]
Put \(T=1458,\ U=459,\ W=178\), and let \(\Gamma\subseteq\Delta\) be the union of the three simplices on \(T,U,W\). These complexes are the duals of the smaller and larger complexes, respectively, in the relative example of [Duval et al., Remark 3.6](https://arxiv.org/pdf/1504.04279#page=9), after taking complements on the six colors. The following verifications are direct.

**Homology.** The complex \(\Delta\) is 2-Leray. In order, delete each interval in the table.
\[
\begin{array}{c|rrrrrrrrrr}
 \text{bottom}&49&47&57&17&19&14&78&59&45&15\\
 \text{top}&4579&4578&5789&1789&1589&1458&789&589&458&158
\end{array}
\]
At each step the indicated top is the only remaining maximal face containing the bottom edge. The final complex has dimension at most one. To justify the inference in reverse order, on any induced subcomplex the removed faces are empty or the interval from that edge to the restriction of the top. The relative simplicial chains of this deletion have no homology in degree at least two. If the restricted top equals the edge there is only one degree-one generator. Otherwise the relative chains are, up to shift and orientation, the augmented chains of a nonempty simplex on the extra vertices. Exactness for the pair proves the assertion.

Every union of a subcollection of the three simplices of \(\Gamma\) is 1-Leray. Indeed \(U\cap W=\varnothing\); when present start with \(T\) and attach the other simplices, each along a simplex or a disjoint vertex set. The same holds on every induced restriction.

**An interval obstruction.** Suppose each of the first five tetrahedra of \(\Delta\) is the top of an interval with bottom of size at most two and these five intervals are disjoint. They must use at least one of the following five faces:
\[
                    158,\qquad178,\qquad458,\qquad459,\qquad78.       \tag{1}
\]
It suffices to check edge bottoms, since each smaller bottom can be enlarged to an edge inside its tetrahedron, shrinking the interval and preserving disjointness.

Assume that all five faces in (1) are avoided. In \(4579\) the bottom must contain \(7\) to avoid \(459\), hence is one of \(47,57,79\). In \(4578\) it must contain \(7\) to avoid \(458\), and cannot be \(78\), hence is \(47\) or \(57\). If the first choice were also \(47\) or \(57\), both intervals would contain \(457\). Thus \(4579\) has bottom \(79\).

In \(1789\) and \(1589\) the bottoms must contain \(9\) to avoid \(178\) and \(158\), respectively. The edge \(79\) is taken, so the former bottom is \(19\) or \(89\). Both of these choices cover \(189\), forcing bottom \(59\) in \(1589\). The interval ending at \(5789\) can no longer use \(59,79,78\). Its remaining possible edges are \(57,58,89\). The first would cover \(579\), already used in \(4579\), and each of the other two covers \(589\), already used in \(1589\). This proves (1).

## 3. The 70-vertex complex

Use 120 copies of \(\Delta\), indexed by \((a,b,c)\in[5]\times[4]\times[6]\), where \([r]=\{1,\ldots,r\}\). In this copy rename the vertices by
\[
 \begin{array}{c|cccccc}
    \text{color}&1&8&4&5&7&9\\ \hline
    \text{vertex}&(1,b)&(8,b)&(4,c)&(5,c)&(7,a,b)&(9,a,c).
 \end{array}
\]
Take their union \(\mathcal K\), identifying identical labels. It has \(2\cdot4+2\cdot6+5\cdot4+5\cdot6=70\) vertices. Every tetrahedron in the first five positions is private to one copy since its labels determine all three indices. The last tetrahedron depends on \(b,c\) only. Thus there are \(5\cdot120+4\cdot6=624\) facets, all of size four.

**The Leray bound.** Order the copies lexicographically. The intersection of a copy with the union of its predecessors consists of exactly the following simplices, taking the union of those present:
\[
                  T\text{ if }a>1,\quad
                  U\text{ if }b>1,\quad
                  W\text{ if }c>1 .
\]
Indeed changing only \(a\) to a smaller value gives exactly the common colors in \(T\), and likewise for the other coordinates. If more coordinates differ, common vertices still lie in the simplex corresponding to the first changed coordinate, which decreased. These are simplices in the current copy, and every face of each indicated simplex is shared. Thus all these intersections are 1-Leray. This remains true after restricting to an arbitrary subset of global vertices. By Mayer–Vietoris, attaching a 2-Leray copy along a 1-Leray intersection preserves the 2-Leray property, since the incoming homology groups in dimension \(i\ge2\) of the two parts and in dimension \(i-1\) of the intersection all vanish. Induction proves that \(\mathcal K\) is 2-Leray.

**The partition bound.** Suppose a partition of \(\mathcal K\) had bottoms of size at most two. Every private tetrahedron must be the top of its interval since it is maximal. The interval stays within the copy, as it consists of subsets of the tetrahedron. By (1), the five private intervals of each copy must use a face of one of the five indicated types. Two copies cannot use the same face for this purpose, by disjointness and privacy of their tops. But the numbers of distinct faces of the five types, in order, are
\[
                 4\cdot6,\quad 5\cdot4,\quad 4\cdot6,\quad
                 5\cdot6,\quad5\cdot4 .
\]
Their sum is \(118<120\), a contradiction.

Consequently \(I=I(\mathcal K)\), explicitly specified by the complements of those 624 tetrahedra, has \(\operatorname{spdim} I\ge3\) and \(\operatorname{pdim} I\le2\).

**Exact values.** The columns of the three-dimensional simplicial boundary map are independent since \(\widetilde H_3(\mathcal K;K)=0\) and there are no higher faces. A nonsingular square minor therefore matches all tetrahedra to distinct incident triangles. Use the resulting two-element intervals and leave all smaller unused faces as singletons. This proves \(\operatorname{spdim} I=3\).
For the ordinary dimension take the link of the edge \(\{(1,b),(8,b)\}\) for a fixed \(b\). In this link the private tetrahedra \(1789,1589\) supply paths
\[
                    (7,a,b)\;-\;(9,a,c)\;-\;(5,c)
\]
for all \(a,c\). The four paths using \(a,c\in\{1,2\}\) form a subdivided four-cycle. The link is a graph, so this gives nonzero first homology over every field. The Koszul argument in Section 1 implies \(\operatorname{pdim} I=2\). The lcm-lattice \(L_I\) is finite atomistic, with the displayed minimal generators as atoms, and violates part (1).

## 4. Part (3)

For clarity the ten-variable example from the previous work can be verified independently by the same support dictionary. Let \(J\) be the product of the squarefree Veronese ideals of degrees \(2,2,3\) on pairwise disjoint blocks of sizes \(3,3,4\). The squarefree support family of \(J\) has minimum size seven. Its alternating count is
\[
               \sum_{U\text{ in }J}(-1)^{|U|}
                       =(3-1)^2(-4+1)=-12 .
\]
An interval of positive length contributes zero. If all tops had size at least eight, the only possible negative contributions would come from singletons of size nine, of which there are just ten. Thus \(\operatorname{sdepth}J=7\), with the lower bound given by singletons.

For the quotient the allowed squarefree supports are those failing at least one of the block thresholds. The [96-interval certificate](j334_Q7.txt), copied from the prior job, partitions them with tops of size at least seven. The same support-space argument applies to the quotient. The alternating count is \(12\), and the maximum support size is eight. There are exactly twelve supports of size eight, since both missing variables would have to belong to one block, in \(3+3+6\) ways. Achieving all tops of size eight would require twelve singleton intervals of that size. No such top would remain to cover the empty set. Therefore \(\operatorname{sdepth} S/J=7\). The lattice of \(J\) satisfies \(\operatorname{spdim}_I L_J=\operatorname{spdim}_Q L_J=3\), violating part (3).

## 5. Checks and scope

Run `python3 -I check.py` in this directory. The [script](check.py) verifies the ten free-edge deletions, all 810 disjoint edge-bottom choices at the five private facets, every lexicographic intersection of copies as an equality of face sets, the vertex and facet counts, and all 944 quotient supports in part (3). See [check.log](check.log). With `--generators` it also prints the 624 squarefree generators in lexicographic order of vertex labels.

The naive gluing of the relative complex along all of its excluded faces has no induced-subcomplex justification. The three independently varying labels avoid that obstacle by ensuring that every actual intersection is a union of the specified simplices. The new example requires no SAT result or conjecture about relative complexes. A natural further test is to lower the vertex count by optimizing the overlap pattern.

## References and supporting material

Bogdan Ichim, Lukas Katthän, Julio José Moyano-Fernández, *Stanley depth and the lcm-lattice* (2014), [arXiv:1405.3602](https://arxiv.org/abs/1405.3602).

[Problem statement](../problem.md) · [Earlier material](../result.md)

[check.log](check.log) · [check.py](check.py) · [j334_Q7.txt](j334_Q7.txt)
