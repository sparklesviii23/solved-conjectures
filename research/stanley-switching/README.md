# Stanley’s vertex-switching reconstruction conjecture

**Status: open in general.** This is the project index. Read the conjecture first, then the research updates in order. The results that are proved or checked have their own linked proof packages.

[Open discussion: Stanley Issue #1](https://github.com/sparklesviii23/solved-conjectures/issues/1) · Milestone comments and discussion

## The original problem

For a finite simple graph on at least five vertices, make one card for each vertex by toggling every adjacency incident to that vertex, without deleting the vertex. Forget the labels, but keep the multiplicities of isomorphic cards. **If two graphs have the same multiset of cards, must the original graphs be isomorphic?**

[Richard P. Stanley, *Reconstruction from Vertex-Switching* (1985)](https://math.mit.edu/~rstan/pubs/pubfiles/63.pdf). This is not the vertex-deletion reconstruction conjecture. Stanley proved reconstruction when the order is not divisible by four; here the unresolved general target is for orders divisible by four in the remaining range. Neither a proof for a symmetry class nor a finite check of examples closes that target.

## Research thread (oldest first)

For the attempt files through Update 05 and their verification logs, see the [Stanley-only working archive](stanley-working-archive.zip). Later results are linked below. The messages below give the sequence of ideas, what worked, and what did not. The archive contains 243 portable research files, not unrelated work or scheduling files. Historical explorations are distinguished from the later checked proof packages.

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

### Update 06 · Push the finite orbit audit to size eight

Two independent exact enumerations covered all 576 subgroups of a fixed Sylow 2-subgroup on eight sites. Each found 32 repeated normalized down-shadow signatures, all confined to transversals of the invariant bottom pairs. This closed the all-2-group case for even orbit sizes two, four and eight. The next update replaced the finite audit with a uniform argument.

### Update 07 · Rule out minimum-support collisions at any even orbit size

A balanced downward-harmonic trade of minimum support is exactly the alternating set of transversals of a matching. In the 2-group setting the matching must be the invariant bottom partition. This ruled out collisions whose two signed orbits both have minimum support, but left larger support open at that stage.

### Update 08 · Remove the orbit-size cap entirely in the mixed 2-group case

An invariant quadratic count forces balanced selections at every split in a binary hierarchy. Instead of assuming minimum support or checking each size, it reduces every hypothetical collision in this case to the pair argument. [Read the all-orders proof](../../results/graph-theory/stanley-two-switching-classes/mixed-two-group-orbits/PAPER.md) and [the intermediate notes](../../results/graph-theory/stanley-two-switching-classes/mixed-two-group-orbits/INTERMEDIATE.md).

### Update 09 · Mixed residual symmetry actions

[Written proof and exact replay](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/README.md). A normal subgroup separates some mixed actions outright; a bound on the remaining cell permutations covers further cases. At the final odd-cell split, independent actions and certain diagonal triple actions cannot support a collision. None of this settles arbitrary mixed symmetry or the full conjecture.

### Update 10 · Coupled triples and matching holonomy

[Proof and exact replay](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/coupled-triples.md). Closed walks in the matching graph restrict the stabilizer; disjoint low-cell matches increase the support a collision would require. The resulting comparison excludes another restricted family, not arbitrary Stanley classes.

### Update 11 · Orientation factorization and remaining triple-cell couplings

[Written proof and local checks](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/orientation-factorization.md). Holding the labels fixed while reversing one sibling orientation negates the signed trade. This excludes every larger triple matching component, and closes a further sibling-only mixed class under explicitly stated cross-packet assumptions. The unrestricted conjecture remains open.

### Update 12 · Cross-packet links between residual triples

[Proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/cross-packet-triples.md) · [Exact supporting replay](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/verify_cross_packet_triples.py). If the two odd coordinate orbits are singletons and all even packets have the residual-triple structure, the proof now handles nonconstant links between different packets. The general conjecture remains open.

### Update 13 · Mixed even packets and larger odd packets

[Proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/odd-packet-transfer.md) · [Exact local replay](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/verify_odd_packet_transfer.py). The case with physical pairs and residual triples now works under the stated odd-packet quotient guard. When the guard fails, only isolated sibling pairs can carry the remaining coupling. Stanley’s full conjecture remains open.

### Update 14 · Distinct cyclic quotients and the nine-point odd packet

[Proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/size-nine-odd-packets.md) · [Exact local replay](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/verify_size_nine_odd_packets.py). No odd quotient can couple to two different residual triples. The first size-nine case also closes when its partner is not divisible by nine. General Stanley remains open.

### Update 15 · Odd quotient rank and larger fibers

[Proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/rank-two-odd-fiber-lifting.md) · [Exact local replay](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/verify_rank_two_fiber_lifting.py). Affine group order bounds the number of coupled triples; a reflection lifts through larger odd quotient fibers under explicit cross-block and partner conditions.

### Update 16 · Joint nine-point packets and coupled character directions

[Proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/joint-odd-quotients.md) · [Exact local replay](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/verify_joint_odd_quotients.js). Both odd packets of order nine are covered in the mixed residual-triple case. Projective stabilizers and matroid components further limit larger couplings.

### Update 17 · Two independent coupled pairs

[Proof and exact local replay](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/independent-coupled-pairs.md). Three coupled pairs need rank at least six. A reflection handles distinct packets under the stated guards. For pairs in one packet, the exceptional group splits two displacement orbits; an exact quadratic test detects certain distinctions, but recovery of that statistic from actual decks is open.

### Update 18 · Partner actions and six independent character directions

[Partner reflection proofs and exact replays](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/partner-reflection-lifting.md) · [Rank-seven coupling reduction](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/coupling-rank-seven.md). The last two-pair affine case closes under the stated guards. The partner method includes synchronized diagonal quotients. Through rank seven, a remaining coupling has at most three pairs, with independent directions if there are three.

### Update 19 · Three independent pairs in two original packets

[Proof and exact replay](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/three-independent-pairs.md). A common reflection rules out the two-plus-one arrangement under the stated block and coprimality assumptions, including the intermediate partner quotient. The general conjecture remains open.

### Update 20 · Coupled characters must be independent

[Proof and exact replay](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/coupled-character-independence.md). Closing the noncoloops under sibling pairing excludes dependent characters in every rank under the prior residual-triple hypotheses. A joint-packet version is conditional on complete simultaneous sign-fiber support.

### Update 21 · Joint sign fibers and primitive kernel cosets

[Proofs](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/joint-sign-fiber-and-primitive-kernels.md). The simultaneous sign-fiber condition now follows in the graph reduction. When primitive fiber kernels differ, lifting over cosets permits some nonconstant blocks. The full conjecture remains open.

### Update 22 · Occupancy rules out the independent paired-label case

[Proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/paired-label-occupancy.md) and [exact supporting replay](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/verify_paired_label_occupancy.js). For the established fixed-exterior private-down reduction and centered ordered-pair action, this excludes every odd fiber size, not only singleton or three-point fibers. The [invariant partition extension](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/invariant-quotient-partitions.md) excludes some dependent quotients as well. The [signed support estimate](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/private-down-support.md) and [primitive fiber order bound](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/primitive-fiber-order.md) give independent tools. Stanley's unrestricted conjecture remains open.

### Update 23 · Centered ternary quotient ranks four and above

[Complementary majority proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/centered-affine-quotients.md) · [replay](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/verify_centered_affine_quotients.js). Complementation makes at least half the noncentral fibers carry a strict majority in a supported set. This excludes every centered ternary quotient of rank at least four under the fixed-exterior hypotheses, even with dependent characters. At rank three with odd fiber size at least three, only the full linear group survives this estimate. [Conditional slices and independent pair flips](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/conditional-occupancy-slices.md) and [the quotient-order divisibility bound](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/quotient-two-divisibility.md) give further tests at low ranks. Noncentered and unrestricted Stanley cases are not claimed solved.

### Update 24 · Centered rank three closed; exact rank-two trade

[Centered ternary rank-three proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/centered-rank-three.md) · [exact orbit replay](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/verify_centered_rank_three.js): excludes every odd fiber size. The singleton replay checks every 13-subset of the 26 nonzero labels for each of the only two candidate quotient groups. The [rank-two classification](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/centered-rank-two-obstruction.md) isolates a real abstract antipodal parity trade for singleton fibers; this is not known to arise from a graph. For larger odd fibers the projected action must be transitive on all sixteen antipodal transversals. Noncentered cases and unrestricted Stanley remain open.

### Update 25 · Affine quotient exclusions without a fixed center

[Center-free proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/center-free-affine-quotients.md): every ternary affine quotient of rank at least four is excluded in the stated odd-packet reduction. At rank three, [the partial translation argument](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/rank-three-proper-translations.md) leaves only the full translation subgroup. The remaining graph tests are [offset balancing](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/affine-translation-offset-balancing.md) and [rank-two packet restrictions](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/rank-two-packet-multiplicity.md). These do not resolve the full conjecture.

### Update 26 · Full translations at ranks two and three

[Rank-three singleton proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/affine-rank-three-singleton.md) · [exact orbit replay](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/verify_affine_rank_three_singleton.js). This closes the full-translation singleton branch, using the ATLAS maximal subgroup list and exact incidence tests. [Regular fiber bounds](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/affine-rank-three-regular-fibers.md) exclude some larger fibers. At rank two, [projection to affine-plane trades](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/affine-rank-two-translated-trades.md) explicitly identifies abstract obstructions that still need a graph argument. The full conjecture remains open.

### Update 27 · Occupancy and coupled three-point rotations

[Occupancy proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/occupancy-pushforward.md) · [coupled-code proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/coupled-three-point-code.md). Independent within-fiber rotations are excluded. With coupled rotations on 27 three-point fibers, any survivor must have a dual codeword of weight 3 modulo 4 and must meet exact inside/outside occupancy counts. This does not resolve coupled actions with such a word or Stanley’s unrestricted conjecture.

### Update 28 · Graph-compatible three- and five-point fibers

[Three-point closure](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/graph-compatible-three-point.md) excludes the remaining full-translation three-point case under the graph-stabilizer hypotheses. [Five-point work](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/five-point-fibers.md) excludes independent transitive fibers and [reduces the linked case](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/linked-five-point-profiles.md) to a common profile histogram and separate deletion equations. The linked and other branches remain open.

### Update 29 · Five-point graph-compatible case closed

[Linked transitive closure](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/linked-five-point-closure.md) · [nontransitive reduction](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/five-point-nontransitive-reduction.md) · [remaining paired cases](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/five-point-paired-closure.md). This completes the five-point case with the stated full affine translations and graph-stabilizer hypotheses. Larger fibers, more restrictive markings and the unrestricted conjecture remain open.

### Update 30 · Seven-point fibers and independent odd graph fibers

[Transitive seven-point closure](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/transitive-seven-point.md) also proves an independent-fiber theorem for odd local graph fibers of arbitrary size. [Nontransitive reductions](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/nontransitive-seven-point.md) leave only three seven-point partitions in the stated graph-compatible setup. Unrestricted Stanley remains open.

### What is still open

The unrestricted conjecture remains open. The new proof does not cover classes with no odd orbit, or arbitrary even orbit actions with an odd-prime divisor. The earlier theorem for metabelian two-/four-site mixtures includes some tetrahedral cases outside the new theorem's scope. These are separate from the two explicit sixteen-vertex checks.

## Reuse this layout

The [problem-log template](../PROBLEM-LOG-TEMPLATE.md) keeps the original statement first, puts each substantial attempt in a dated or numbered update, and links proofs and code rather than copying them into the log.

### Update 31 · Reduce the last seven-point partition to nonrigid links

The [seven-point follow-ups](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/README.md#remaining-seven-point-partitions) exclude the paired-triple and four-plus-pair partitions under the same affine and graph hypotheses. For 6+1, independent sextets, rigid links, mixed part systems, and aligned three-position pair links are now excluded. Other nonrigid configurations and the general conjecture remain open.

### Update 32 · Close the seven-point graph-compatible branch

The [Cartesian occupancy proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/seven-point-cartesian-closure.md) changes the support count after compression into a low-degree polynomial bound. It excludes the last linked-pair configuration under the same affine and exterior assumptions. This closes the scoped seven-point branch, not the general conjecture.

### Update 33 · Extend the support method to larger fibers

The [prime-fiber and nine-point updates](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/README.md#beyond-seven-points) rule out transitive cases in five larger prime degrees and narrow the nine-point partitions. The transitive prime-degree results do not cover the remaining nontransitive fibers at those sizes.

### Update 34 · Two nine-point partitions remain

The [six-plus-three, three-triple, and two-four-orbit proofs](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/README.md#beyond-seven-points) exclude those partitions under the same affine and exterior assumptions. The 8+1 partition and the transitive nine-point case are still open at this stage, as is full Stanley.

### Update 35 · Close the scoped nine-point model

The [remaining nine-point cases](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/README.md#beyond-seven-points) are excluded under full translations and the stated fixed-exterior hypotheses. The same methods eliminate the nonrigid triple-partition case for transitive fifteen-point fibers. The general conjecture remains open.

### Update 36 · Close the nonrigid fifteen-point model

The [tensor-product support proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/fifteen-point-tensor-support.md) closes the last aligned case under the graph-compatible affine assumptions. Some rigid fifteen-point cases and the unrestricted conjecture remain open.

### Update 37 · Close the transitive fifteen-point model

The [rigid and primitive analysis](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/fifteen-point-transitive-closure.md) finishes the transitive fifteen-point scope, and [the fourteen-plus-one analysis](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/fourteen-plus-one.md) addresses several nontransitive branches. General Stanley remains open.

### Update 38 · Complete the fourteen-plus-one branch

The [new nonrigid proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/fourteen-plus-one-nonrigid-closure.md) completes 14+1 in the scoped affine model. A [prime-strip filter](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/fifteen-point-prime-strip-filter.md) covers 61 fifteen-point partition patterns, including overlaps with prior reductions.

### Update 39 · Complete the ten-plus-five branch

The [new mixed-size proof](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/ten-five-closure.md) completes 10+5 in the scoped affine model. [Unequal rigid links](../../results/graph-theory/stanley-two-switching-classes/mixed-residual-actions/unequal-rigid-links.md) also exclude part of the 12+3 branch. General Stanley remains open.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../README.md#ledger)
