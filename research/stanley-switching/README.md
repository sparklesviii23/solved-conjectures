# Stanley’s vertex-switching reconstruction conjecture

**Status: open in general.** This is the project index. Read the conjecture first, then the research updates in order. The results that are proved or checked have their own linked proof packages.

[Open discussion: Stanley Issue #1](https://github.com/sparklesviii23/solved-conjectures/issues/1) · Milestone comments and discussion

## The original problem

For a finite simple graph on at least five vertices, make one card for each vertex by toggling every adjacency incident to that vertex, without deleting the vertex. Forget the labels, but keep the multiplicities of isomorphic cards. **If two graphs have the same multiset of cards, must the original graphs be isomorphic?**

[Richard P. Stanley, *Reconstruction from Vertex-Switching* (1985)](https://math.mit.edu/~rstan/pubs/pubfiles/63.pdf). This is not the vertex-deletion reconstruction conjecture. Stanley proved reconstruction when the order is not divisible by four; here the unresolved general target is for orders divisible by four in the remaining range. Neither a proof for a symmetry class nor a finite check of examples closes that target.

## Research thread (oldest first)

For the full set of preserved attempt files and their verification logs, see the [Stanley-only working archive](stanley-working-archive.zip). The messages below give the sequence of ideas, what worked, and what did not. The archive contains 243 portable research files, not unrelated work or scheduling files. Historical explorations are distinguished from the later checked proof packages.

### Update 01 · Encode the deck as a quotient of the Boolean cube

Represent graphs in one switching class by a sign vector on a fixed Seidel matrix. Then switching one vertex toggles one bit. Equal decks give a difference of two orbit measures in the kernel of cube adjacency. This isolates the only relevant Walsh level when the order is divisible by four, but it does not rule out a difference at that level.

### Update 02 · Test promising structural families

Studied twin blocks, clique-class occupancy, symplectic examples, and small signed symmetry groups. Several restricted calculations and local obstructions were useful. Their assumptions or finite scope prevented a general proof. The early archive preserves the derivations, counterchecks, and replay sources, including approaches superseded later.

### Update 03 · Exact reconstruction for two explicit 16-vertex classes

Independently checked that each of two selected switching classes has 2,816 graph isomorphism types and no repeated deck within its class. The [existing result package](../../results/graph-theory/stanley-two-switching-classes/README.md) contains the original manuscript, exact replay, verification and Lean supporting checks. This is not an exhaustive check of every 16-vertex switching class.

### Update 04 · Use an odd orbit to remove the sign ambiguity

An odd symmetry orbit lets the signed action be rewritten as ordinary permutations plus global sign reversal. In a hypothetical collision there must be exactly two odd orbits with their counts off balance by one; all even orbits must be balanced. Each block then obeys its own downward-incidence equation. This is a structural reduction, not yet a reconstruction theorem for all mixed orbits.

### Update 05 · Prove the mixed two- and four-site theorem

With a metabelian full symmetry group and both odd and even coordinate orbits, if every even orbit has size two or four the conjecture holds for that switching class at every graph order from eight upward. Normal subgroups handle the tetrahedral images. In the remaining case, a hypothetical collision forces a parity rule across the four-site blocks, but one actual graph swap violates it. [Paper, exact replay and proof notes](../../results/graph-theory/stanley-two-switching-classes/mixed-small-orbits/README.md).

### What is still open

The unrestricted conjecture remains open. The new theorem does not cover classes with no odd orbit, larger even orbits, or nonmetabelian symmetry groups in general. The next research tasks are to extend the orbit and parity arguments without assuming small even orbits, and to find a replacement for the odd-orbit gauge when no such orbit exists. The two sixteen-vertex checks and the all-orders mixed small-orbit theorem are different results.

## Reuse this layout

The [problem-log template](../PROBLEM-LOG-TEMPLATE.md) keeps the original statement first, puts each substantial attempt in a dated or numbered update, and links proofs and code rather than copying them into the log.
