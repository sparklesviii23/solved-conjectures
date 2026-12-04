# Independent audit of the general-k proof

**Conclusion.** Every finite target in the question has a uniquely maximizing design. There is no bound on its number of maximal length-two helices and no least failing k. The word below is chosen from the target alone. The comparison is with every compatible noncrossing partial matching on the full backbone, including competitors with isolated pairs, adjacent pairs, or forbidden motifs.

## The construction on the actual input class

Use one face for the exterior and one for the interior of each target pair. A pair is the edge joining its face to its nearest enclosing face. Mark the face of every directly unpaired backbone position. Containment of noncrossing intervals makes this a rooted tree, including for disconnected top-level components. The paired degree counts a nonroot face's parent edge and all its paired children. At the exterior it counts only paired children. Motif freedom gives degree at most four, or at most two at a marked face. These are precisely the archived predicates in RNA.Motifs.

A helix continues inwards across a nonroot face with exactly one paired child and no dots. Indeed no backbone position intervenes between the two openings or between the two closings, since any such position would be a dot or belong to an additional child. Conversely an immediately stacked pair leaves room for neither one. The equivalence is also the upstream theorem RNA.stacked_iff_unique_pairedChild_no_unpaired. Partition the edges into the resulting maximal chains. Each chain in this problem has at least two edges.

Fix the child order by increasing opening position. Label each edge by the letter on its opening. Put the Watson–Crick complement on the closing and put A at every dot.

- Give the exterior children distinct initial letters from G,C,A,U in that order. The branch starting in C has direction C. Every other branch has direction G. All descendants inherit their branch direction D.
- At each nonroot chain end, give its child chain heads distinct initial letters from D,A,U in that order. After the head, use D for every remaining edge of a chain.

The lists fit the degree bounds. Every A/U edge, called gray below, has an unmarked parent face because a marked exterior has at most two children and a marked nonroot face at most one. Its child face is an unmarked intermediate face with just one child, labeled D, since its chain has length at least two. Thus **neither end of a gray edge is marked**. In particular two successive outward gray edges are impossible.

At each face all letters on incident edges read away from that face are different. The returning letter at a chain end is the complement of D, distinct from D,A,U. At an intermediate face the only outward child starts in D, distinct from the returning letter whether the incoming opening was D, A or U. The same-direction property also holds on the C branch. At the root the assignment itself is injective. This is exactly RNA.LocallyDistinct, which compares sibling openings and each child opening with the parent's closing.

## A decoder for every face at a fixed signed height

Immediately before position i, the target pairs then open are exactly the path from the exterior to the current face. The test on the zero-based arc (l,r) is l < i ≤ r. Write h for the prefix count of G minus C, and r₀ = |h| for its radius. Every completed pair cancels and every dot has weight zero. Thus h is the sum of G/C weights of the outward letters on that path. At an A/U position the inclusive height in Lean and the height immediately before the position agree. The checked identity height_eq_open_before states this on RNA.SecondaryStructure.

All advancing steps on a nonempty-radius path are G when h is positive and C when h is negative. At each radius j from 0 to r₀−1 the path takes one of three blocks

| Digit | Outward letters | Charge at this radius |
|---|---|---:|
| direct | D | 0 |
| via A | A D | +1 |
| via U | U D | −1 |

After the r₀ blocks the path may end with one further gray letter. This exhausts every path because a gray edge preserves the radius and its unique continuation advances it. The entry face at radius r₀ is the face reached by the completed blocks before this optional last letter. A path of radius zero has the exterior as its entry face.

For a signed level t define bₜ before i as the sum of A-minus-U charges over **target-paired** positions of level t strictly before i. The two endpoints of a gray target pair have the same height because its strict interior consists of completed target pairs and dots. Completed gray pairs therefore cancel separately at each t. So bₜ is the sum of the opening charges of the gray edges of level t on the open path. The identity prefix_eq_open proves this on the archived definitions for all n.

For j < r₀, take t = j on the positive branch and t = −j on the negative branch. The path visits this radius in just one completed block. Hence bₜ is exactly that block's digit value. Reading the lower counters in increasing radius reconstructs every completed block and the full outward letter word of the entry face. At nonzero height its sign supplies D even if the two divergent children of the exterior were G and C. At zero the reconstructed word is empty. Since child openings are distinct at each face, one word from the root leads to at most one face, by induction over its letters. Thus the counters identify the entry face at fixed signed height. Equivalently, they distinguish the connected components at that height. Within a component there is just the entry face and its possible gray children.

At a dot the current face is marked and cannot be the child of a gray edge. Its entry face is therefore marked. At a U, the gray pair is opening or closing. At its opening the current face is the parent of the gray edge. That parent cannot itself have an incoming gray edge, since a gray child has only an advancing continuation. At its closing the open path ends with the gray edge itself. In both orders the entry face is the same unmarked parent. Consequently at equal signed height a dot and a U have distinct entry faces and differ in a strictly lower counter. At radius zero there can be no equal-height dot/U candidate, since both would have to use the exterior entry face.

This gives all fields of AddressAudit.TraceData for every target. At each A/U position take its completed-block digits and its optional last letter. The predicate markedEntry on outward words says that following the word from the exterior reaches a marked face. It is false on unrealizable words. At G/C positions use empty digits and an empty tail, since the trace fields concerning lengths and counters only constrain A/U positions. The path argument gives length_at and counter_at. The two face-incidence arguments give dot_marked and u_unmarked. There is no choice depending on a proposed competitor.

## Why this excludes every tie

Let the target have p pairs. Each compatible pair consumes exactly one letter from the set {G,U}, and the target word contains exactly p such letters. A tie must saturate every G and U. It must saturate every C too since the word has equally many Gs and Cs. Thus its unmatched positions are As.

Inside any competitor A/U pair, every G and C has its partner strictly inside by saturation, noncrossing and disjointness of endpoints. The pair therefore has equal endpoint heights. Separately at each signed height h, the number of unmatched As is fixed to the total As there minus the total Us there. The target realizes this number with its dots.

If a competitor pairs a target dot, take such a dot of smallest radius. All lower-radius target dots are still unmatched. At each such signed height the preceding count forces equality of the entire target and competitor unmatched sets there. The U paired to the selected dot has the same height. On the strict interior of that arc, the target-paired A/U letters at each lower t are consequently matched internally by the competitor, in canceling pairs at that same t. Both endpoints have zero contribution to every lower counter. The two prefix vectors must agree there, contradicting the decoder. This argument works if the U comes first as well.

It remains to identify the matching on the retained positions after deleting all dots. One can use the archived saturated uniqueness theorem, or argue directly. Assign to each face its root-path word in the free group on A,G with inverse letters U,C. A simple path in the tree is reduced because outward letters at a face are distinct. Hence distinct faces represent distinct group elements. The contour traverses each embedded edge once each way. Inside a pair of any compatible perfect noncrossing matching the intervening word reduces to the identity, by induction on its length. Its two endpoint letters must therefore traverse a single embedded edge in opposite directions. The original contour has exactly those two traversals, forcing the target pair. This works also for an adjacent pair with empty interior.

Empty targets, an exterior carrying only dots, multiple dots on one face, marked exterior degree two, and fully paired inputs all satisfy the argument. No finite-size hypothesis or C3 certificate is used.

## End-to-end Lean check

**ContourProof.all_targets** takes an arbitrary natural backbone length, an archive secondary structure, motif freedom, and the exclusion of maximal length-one helices. It returns RNA.Designable T with the witness FaceLabels.word T. **ContourProof.every_budget** instantiates the exact k ≥ 4 statement using the archive's count of maximal length-two helices.

FaceLabels.lean labels each pair by its index among the actual ordered children of its parent. In a stack the index is zero. A gray opening therefore has no outward stack predecessor and is the head of its containing maximal helix. The no-length-one premise gives an inward stacked successor. Its face has one child and no dots. The motif bounds independently rule out a mark at its parent. These facts give compatibility, dots carrying A, local distinctness and the single advancing step after a gray head.

PathCodes.lean encodes a completed path from the current face back towards the root. At the last completed radius its histogram recovers the last digit, since all earlier blocks have zero charge there. Removing the recovered block preserves equality of every smaller counter. Induction proves word equality at fixed signed height, including the empty word at radius zero. FacePaths.lean applies this to the actual parent chain. It proves injectivity of the outward word from sibling distinctness and relates the enclosing-pair sets to the recursive path.

ContourProof.lean uses the parent of an unpaired position and the parent of a gray pair as the two entry faces. Immediately before a closing U the open set also contains the U's own pair. It contributes zero to G-minus-C and zero at every strictly smaller radius. The equal-height lower counters therefore reconstruct the same actual face, contradicting its two mark statuses. This supplies RankedSeparation with rank Int.natAbs directly. A separate TraceData record is unnecessary. AddressAudit.ranked_of_open_address checks the conversion to strict interior scores. TieAudit.unique_of_ranked supplies the comparison with every compatible competitor. All parts, including the actual tree constructor, are now joined in the checked declaration.

Run `bash replay_lean.sh` from this job. The script builds all six proof modules in an empty temporary directory with warnings treated as errors, using the pinned archive imports, and runs Lean's kernel declaration replay on each module. lean_replay.txt records the toolchain, theorem types, axiom reports and replay results. The archived manuscript SHA-256 is `05ce186228122fd0911013a2bcd483df0869b70bda8cacbdc493815fad0f109c`. The source of TieAudit has SHA-256 `054604c925bf3b9c0ee4d217b8037ea692585b60119d4f972b672ef3d24d20cb`. The upstream archive has base commit `bf7541f36d03d935f44745d4fc0a2ffc5f5e20be`.

## A falsified simplification

For any L≥3 write Sₘ(X) for m nested pairs around X and let P = S₃(empty). Put B = S_L(dot) and F = S_L(PP). Use T = S₃(PBF). The nonroot end of the outer three-pair stem has three children, labeled D,A,U. The root direction is G. The dot in B and the U closing the gray child of F both have signed height L+2. Their paths have exactly one differing completed digit, at level 3, where they chose A and U respectively. The counter difference there has magnitude two. All other lower coordinates agree. Swapping B and F reverses the order of the candidate positions. Prepending P as a separate exterior branch reverses the sign of the central branch.

Thus **no fixed number of the immediately preceding radii suffices** for this labeling, even on targets with zero length-two helices. Given window width W, choose L−1>W. Even retaining all lower coordinates modulo two loses the distinction on this family. This obstruction concerns the proposed coordinate simplifications. The full signed-address construction designs every member.

For L in {3,4,9,17}, both directions and both orders, the direct strict-interior sums and both independent fold counters agree with the formulas. At L=17 the collision is at radius 19 and only radius 3 distinguishes it. A separate domain mutation gives the excluded target `(.)(.)(.)` the compatible word `GACCAGAAU`. The single-pair gray head touches a dot and its two optima differ by replacing (7,9) with (8,9), in one-based numbering. This checks the role of the no-isolated-helix hypothesis for the construction. All inputs and independently replayable exact results are in audit_controls.py and controls.json. Run `python3 -BIS audit_controls.py --fresh`.

## Prior evidence

Haleš et al. give the saturated-design result in the strict Watson–Crick model. Boury et al. establish all-long coverage through a coloring criterion and exhibit nonseparability with minimum helix length two. Failure of that criterion leaves open the existence of a different designing word. Jogalekar's proof for at most two length-two helices and the public C3 artifact precede the present unbounded argument. [Haleš et al.](https://arxiv.org/abs/1603.03577) · [Boury et al.](https://doi.org/10.1186/s13015-025-00278-6) · [Jogalekar](https://arxiv.org/abs/2608.25194) · [C3 release](https://github.com/xxxxx119/rna-design-3)

The local C3 baseline uses the same two motif bounds, the marked exterior convention and unrestricted compatible competitors. It closes simultaneous tables for the translated mod-2 and mod-8 palettes through every short-count split and every same-length long-chain transition until the joint state repeats. Its uncached verifier reproduced 80 rows and 5,578 accepted root cases. See c3_replay.txt. This baseline does not provide induction in k. The decoder proves the unbounded step directly.
