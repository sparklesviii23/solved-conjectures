# Polynomial-time reachability and recurrence for the binary annihilating walk

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/logic/bucharest-logic-physics-3-istrate-2026/report) · Proposed proof

## Abstract

A legal move on a binary hypergraph configuration flips all bits on an edge containing a one. The proposed algorithm decides reachability and recurrence in polynomial time on finite connected hypergraphs. It first separates vertices with equal incidence rows. The remaining cases combine linear conditions over the field of two elements with a test for legal activation. The decision bound does not estimate the expected hitting time of the random walk.

## Introduction

### The problem

A move flips every bit on a chosen hyperedge, but it is legal only when at least one of those bits is already on. The proposed algorithm decides whether one configuration can reach another and which configurations can recur. It accounts for the legal-move condition as well as linear parity constraints.

### Method

Adding the edge vectors modulo two records the net change of a sequence of moves. It loses the order in which the moves can be made. The activation argument recovers the missing legality conditions after separating vertices that always flip together.

## Decision theorem

[Istrate et al., arXiv:1909.12353, Definition 18, Lemma 6, Open problem 1 and Theorem 15](https://arxiv.org/pdf/1909.12353) consider a finite connected hypergraph and configurations of zeros and ones. A move flips every bit on one nonempty edge provided at least one of its bits is one. Treat duplicate edges as one and discard empty edges. Use reflexive reachability, with the positive-length variant specified below.

Write \(x,y\) for the given start and target, \(d_e\) for an edge indicator, and \(W=\operatorname{span}_{\mathbb F_2}\{d_e\}\). Call vertices twins if their incidence rows are equal. First require \(x+y\in W\), the paper's linear system. Subject to this test:

* If \(x\) takes both values in some twin class, the answer is **yes**.
* Otherwise collapse each twin class to one bit, writing \(x,y\) also for the resulting states. If every resulting edge has at most two members, the answer is **yes iff** \(|y|\le |x|\), counting live classes.
* If some resulting edge has at least three members, the answer is **yes iff** \(x=y\) or \((x\ne0\ \text{and}\ y\ne\mathbf1)\).

In particular the decision problem belongs to **P**. No group calculations are needed to run the test. For a dense \(n\)-by-\(m\) incidence array one can compare the rows directly and do Gaussian elimination in \(O((n+m)^3)\) bit operations. Recurrence also belongs to P.

## Preparations

All sums in the proof are binary. Every move changes the state by \(d_e\), proving the necessary linear test. A flip is reversible by the same edge if that edge is mixed. The complement reverses every legal transition, since \(x\to x+d_e\) iff \(\mathbf1+x+d_e\to\mathbf1+x\). Zero has no outgoing move and \(\mathbf1\) no incoming move.

A mixed twin class stays mixed after any moves. Thus all edges through it are freely flippable, meaning that the net change by their vector can be realized from every state in this invariant set. If \(e\) is freely flippable and \(f\) intersects \(e\), then \(f\) is freely flippable too. When \(f\) is zero, flip \(e\), then \(f\), then \(e\) again. The two uses of \(e\) may themselves be paths. Connectivity propagates this to all edges. This proves the first case. Otherwise the class bits remain identical and the linear test forces the same for \(y\). Collapse exactly, since both guards and toggles are unchanged on these class bits. The resulting system is twin-free.

If all edges have size one or two, two-edges form a connected graph for more than one vertex. Swaps on a spanning tree permit every permutation, since a swap of unequal bits is a legal reversible move and equal bits need no action. Two lives can be brought onto an edge and deleted. If a singleton is present any individual live bit can be deleted after rearrangement. In its absence the linear test implies equal parity, exactly the remaining condition. This proves the second case, including a one-vertex system by direct inspection. The source's three-edge example in Theorem 15(a) collapses to a star, where the proposed increase in live-class count is impossible.

## Separating the edge families

Consider the activation digraph on edges, with \(e\to f\) when the indicator \(d_e\) is nonconstant on \(f\), i.e. \(f\) meets \(e\) and also leaves it. The inclusion-maximal edges are connected by intersections, and intersecting distinct maximal edges have arrows in both directions. Every nonmaximal edge has an arrow to a containing maximal edge. Let \(\mathcal E_0\) be the strongly connected component containing the maximal edges, equivalently all edges reachable from them. Write
\[
           W_0=\operatorname{span}\{d_e:e\in\mathcal E_0\}.
\]
It covers all vertices in the sense that the edges in this family do. Partition vertices into blocks by their incidence restricted to \(\mathcal E_0\). No edge outside \(\mathcal E_0\) can be hit by an arrow out of this family. Thus **each outside edge is entirely within one block**.

If any block contains more than one vertex, twin-freeness of the entire system forces some outside edge \(f\) strictly contained in a block \(C\), with \(\varnothing\ne f\subsetneq C\). This case is treated first. Otherwise the outside edges are singletons and the principal family itself is twin-free. That case is treated by a linear argument below.

## Case A. A proper nonempty edge inside a block

Call a state pure if it is constant on each block and mixed otherwise. Every coset of \(W_0\) consists entirely of pure states or entirely of mixed states. In a mixed coset all members communicate by \(\mathcal E_0\) alone, using the mixed-class argument on this family, whose edges form a connected hypergraph.

**Pure cosets.** Any pure \(x\ne0\) can reach a pure state \(p\) in its \(W_0\)-coset that is one on \(C\), by a path of principal edges. Indeed in the connected quotient on blocks bring a one toward \(C\) along a shortest path from the current set of ones, flipping an edge into the next zero block and decreasing the remaining distance. By complement reversal, any pure \(y\ne\mathbf1\) can be reached from a pure state \(q\) in its coset that is zero on \(C\). If the two cosets are the same, use
\[
             x\ \Rightarrow\ p\ \to\ p+d_f\
                  \Rightarrow\ q+d_f\ \to\ q\ \Rightarrow\ y .
\]
The two middle states are mixed and in the same \(W_0\)-coset. The two single flips of \(f\) are legal. Thus within a pure coset every interior state (neither zero nor all ones) communicates with every other, and the same statement permits the all-one start and zero target when present.

**Crossing cosets when \(\dim W_0\ge2\).** An outside edge \(g\) joins the cosets \(X\) and \(X+d_g\). The argument shows that their interior states communicate.

1. For two mixed cosets, a flip of \(g\) can be made from any state. If initially zero there, first toggle a principal edge containing the block of \(g\), then \(g\), then undo the first toggle. Both principal operations are available in mixed cosets. This works in the reverse direction too.
2. For one pure and one mixed coset, \(g\) must be a proper subset of its block. In the pure coset choose an interior state which is one on this block to enter the mixed coset by \(g\). Choose another which is zero there to return from its translate by \(d_g\). Both choices exist since that block bit is a nonconstant affine functional on the coset and each value occurs at least twice. Only one of the two forbidden endpoints can have the chosen bit. The within-coset communication already proved handles arbitrary interior endpoints.
3. For two pure cosets \(g\) is an entire block. Translate both cosets first by \(d_f\), obtaining two mixed cosets. Apply step 2 to enter and leave these and step 1 between them.

Every coset has an interior state. The graph of cosets under adding all outside edge vectors connects exactly those cosets differing by a vector of \(W\) modulo \(W_0\). This proves the third decision rule in this case, using pure-coset paths at the ends if necessary.

**When \(\dim W_0=1\)** the sole principal edge is the whole vertex set. The only pure states are zero and all ones, the coset \(W_0\). All others are mixed. In the quotient vector space modulo \(W_0\), paths within any coset of \(W/W_0\) can connect all its nonzero points without visiting zero. Indeed choose a basis from the projected edge vectors, obtaining a spanning hypercube in each such coset. Deleting at most one vertex leaves the others connected, by permuting coordinates and routing nonzero bit vectors through the all-one vector after translating the deleted point to zero. Step 1 above lifts these moves. If starting at \(\mathbf1\), one may enter a mixed state with \(f\), reach any required mixed state in \(W\), or go directly to zero by the whole edge. Complement reversal handles a zero target. This completes Case A.

## Case B. A twin-free strongly connected family with a large edge

All blocks now are singletons. Since the third decision case applies, some edge of \(\mathcal E_0\) has at least three vertices. Write \(V_2=\mathbb F_2^V\). For \(e\in\mathcal E_0\) and vertices \(i,j\in e\), the involution
\[
             X\longmapsto X+(X_i+X_j)d_e
\]
is an identity or a legal reversible move on each input. Let \(\Gamma\) be the group generated by these involutions. The following argument extends the transvection approach of the earlier local release. For each principal edge let
\[
 \Phi_e=\{a\in V_2^*: X\mapsto X+a(X)d_e\ \text{belongs to }\Gamma\}.
\]
Each functional here annihilates both \(d_e\) (by invertibility) and \(\mathbf1\) (fixed by the group). Composition thus adds such functionals, making \(\Phi_e\) a subspace. The sum of the \(\Phi_e\)'s is \(\mathbf1^\perp\), since all vertex differences on principal edges occur and these edges connect the vertices.

Say \(e\rightsquigarrow f\) if evaluation at \(d_e\) is nonzero on \(\Phi_f\). This includes all original activation arrows among principal edges, so this new digraph is strongly connected. Conjugating \(X\mapsto X+a(X)d_f\) for \(a(d_e)=1,\ a\in\Phi_f\), by \(X\mapsto X+b(X)d_e\) for \(b\in\Phi_e,\ b(d_f)=0\), gives the map with center \(d_f\) and functional \(a+b\). Consequently
\[
            e\rightsquigarrow f
        \quad\Longrightarrow\quad
            \Phi_e\cap d_f^\perp\subseteq\Phi_f .                \tag{3}
\]

**Equal dimensions.** The subspace on the left of the inclusion in (3) has dimension at least \(\dim\Phi_e-1\). It annihilates \(d_e\), whereas \(\Phi_f\) does not. Hence \(\dim\Phi_f\ge\dim\Phi_e\). Strong connectivity makes all dimensions equal to some \(k\). Every such arrow must be reciprocal, since otherwise \(\Phi_e\) would itself be in the intersection, contradicting equal dimension. For neighbors \(e,f\) the arguments therefore have
\[
      \Phi_e\cap\Phi_f=\Phi_e\cap d_f^\perp=\Phi_f\cap d_e^\perp,
                       \qquad \dim(\Phi_e+\Phi_f)=k+1.          \tag{4}
\]

**Common ambient space.** At some edge \(e\) the rank of the restriction \(\Phi_e\to W_0^*\) is at least two. Indeed take three distinct vertices \(i,j,l\) in a large principal edge. The functionals \(X_i+X_j,\ X_i+X_l\) are nonzero and distinct on \(W_0\) by twin-freeness, hence independent over \(\mathbb F_2\). This rank property propagates to all neighbors \(f\) by (4). The common hyperplane retains at least one nonzero restriction to \(W_0\), annihilating \(d_e\), and \(\Phi_f\) also has a functional seeing \(d_e\). By connectivity all edges have the property. In particular \(\dim W_0\ge3\), since \(d_e\ne0\) itself is annihilated.

Fix an edge \(e\). Suppose neighbors \(f,g\) have different nonzero evaluations on \(\Phi_e\), meaning the functionals \(a\mapsto a(d_f)\) and \(a\mapsto a(d_g)\) differ there. The hyperplanes \(\Phi_e\cap\Phi_f,\Phi_e\cap\Phi_g\) are distinct. Some member of the first therefore sees \(d_g\), so \(f,g\) are neighbors too. Then \(\Phi_f\cap\Phi_g\) has dimension \(k-1\), and its intersection with \(\Phi_e\) has dimension \(k-2\). Thus some vector outside \(\Phi_e\) belongs to both \(\Phi_f,\Phi_g\). It follows that
\(\Phi_e+\Phi_f=\Phi_e+\Phi_g\).
Neighbors with identical evaluations can be compared through a third one with different evaluation, since the rank just proved is at least two and the \(d_f\)'s span \(W_0\). By connectivity all neighboring sums are the same space. Their span is \(\mathbf1^\perp\). As \(\Phi_f\) sees \(d_e\) for every neighbor of \(e\), (4) now gives the full identity
\[
                   \Phi_e=\mathbf1^\perp\cap d_e^\perp .       \tag{5}
\]

**Paths in and between principal cosets.** By (5), adding \(d_e\) can be achieved by reversible moves whenever both endpoints are interior. Indeed precisely in this case the input lies outside \(\operatorname{span}(\mathbf1,d_e)\), and a functional of (5) takes value one on it. Taking a basis of \(W_0\) from the edge vectors gives a spanning hypercube of each principal coset. Its dimension is at least three. Removing the two possible exceptional states leaves it connected. To verify this, split a cube of dimension \(k\ge3\) into two \((k-1)\)-cubes. If both deletions lie in one half, the intact half connects all survivors by matching edges. If at most one lies in each half, both halves remain connected as above and some matching edge survives. Thus all interior states in each coset communicate. From \(\mathbf1\) a proper principal edge reaches an interior state, and by duality interior states in \(W_0\) can reach zero.

The only outside edges here are singletons. A singleton \(i\) joins interior states between \(X\) and \(X+d_i\) in both directions, possibly using different representatives. In each coset there are at least four choices with bit \(i\) equal to one, since a principal edge toggles that bit. Avoid the states \(\mathbf1,d_i\) so both ends are interior. This proves the desired communication across cosets and completes the reachability proof.

## Recurrence and conventions

For recurrence from \(x\), i.e. reachability from every descendant of \(x\), the recurrent states are precisely the following unique closed communicating class accessible from \(x\).

* A mixed original twin class gives the entire coset.
* In the size-at-most-two quotient, take all states with minimum achievable count. This is zero if there is a singleton, otherwise the parity of the initial count. An isolated one-vertex system with no edges simply stays put.
* In the large-edge quotient, take only zero if \(x\in W\), and otherwise all interior members of \(x+W\).

These statements follow immediately from the decision rules and also give the finite Markov-chain interpretation when every legal move has positive probability and terminal states are held fixed. For mutual accessibility test the two directions separately. If reachability of a state from itself requires a positive-length path of actual flips, test whether at least one legal first neighbor can reach it by the reflexive rule. This still costs polynomial time.

## Verification and limitations

[verify.py](verify.py) compares the formula with search using the original guards. It checks every connected simple hypergraph on up to four labeled vertices, including singleton edges, and deterministic samples through nine vertices. Reverse search identifies strongly connected states so repeated searches can be skipped.

    # In the directory containing the source files
    python3 -I verify.py

The log is [check.log](check.log). The previous linear-system converse alone fails on arbitrary hypergraphs because identical incidence rows may hide a count obstruction. Treating those rows first, and using the block argument when the activation graph is reducible, resolves it. The result is a decision theorem. It does not bound the expected random hitting time or the length of a shortest witness. A natural further test is a constructive polynomial bound on path length.

## References and supporting material

Gabriel Istrate, Cosmin Bonchiş, Mircea Marin, *Interactive Particle Systems on Hypergraphs, Drift Analysis and the WalkSAT Algorithm* (2026), [arXiv:1909.12353](https://arxiv.org/abs/1909.12353).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[check.log](check.log) · [verify.py](verify.py)
