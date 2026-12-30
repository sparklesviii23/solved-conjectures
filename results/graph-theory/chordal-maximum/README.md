# A chordal graph whose maximum Wiener orientation cannot be strongly connected

**Original question.** Does every 2-connected chordal graph have a strongly connected orientation that maximizes directed Wiener index?

**Source:** [Source](https://arxiv.org/abs/2303.11405)

**Research thread:** [Research thread #8](https://github.com/sparklesviii23/solved-conjectures/issues/8).

**The 8,132-vertex graph in counterexample.md is an admissible counterexample.** Its exhibited orientation has directed Wiener index 1,269,286,885. Every strongly connected orientation of the same graph scores at most 1,269,141,220. The strict margin is at least 145,665.

## Claim and admissibility

Conjecture 18 asks whether, for every 2-connected chordal graph, some strong orientation attains the maximum over all orientations. Section 4 sums directed shortest-path lengths over ordered pairs and gives an unreachable pair score zero. Distances to self contribute zero. Thus one orientation beating every strong competitor suffices. [Source, section 4 and Conjecture 18](https://arxiv.org/pdf/2303.11405#page=7).

Write H for the 132-vertex core, P for the M=8,000 outer pages on wu, and G for their union. The graph and arc lists are specified in counterexample.md and implemented in counterexample.py. Start at edge wu, add the path vertices from p16 down to p1, then vertices 18 through 8131 in order. Each attaches to an earlier clique of size at least two. Reversing the order gives a perfect elimination ordering. After deleting any one vertex, at least one initial endpoint survives and each later surviving vertex has an earlier surviving neighbor, so the remaining graph is connected. All edges are simple. The Lean numbering sends p0 to 0 and pi to 18−i for 1≤i≤17, fixing labels from 18 onward. Its gate pairs and the extra edge 18–19 give exactly these earlier neighbors.

## Why the two return cases cover every strong competitor

Reversing all arcs exchanges the two directions of every distance and preserves the sum. Normalize to u→w. In a strong orientation the return d(w,u) is finite and realized by a simple path. Such a path stays in one component of G−{w,u} between its endpoints. The outer-page route has length 2. In the main fan, a path must start w→pi and then follow the consecutive vertices through u, giving length at most 17 with equality only for i=1. In the side component the only terminal neighbors are A and B. A route using just one has length 2. A route using both consists of the two terminal edges and a simple A–B path.

To bound the A–B length, a path across a rooted edge uses the edge itself or a single child branch. In the branch, deleting its child vertex separates the two subbranches away from their shared terminals, so the lengths of its two consecutive subpaths are bounded by the two child-edge widths. Each spine edge with ears or pages has width 2, regardless of their number. Starting with width 1 on S6–C, the six successive bounds add 2 each to give 13 on A–C. The B–C edge adds 1, giving at most 14 on A–B and 16 across the side. This proves d(w,u)≤17.

Every finite distance in G is at most 35. A simple path has at most 32 vertices outside the two page classes. Each internal page uses both common neighbors of its class, which precludes a second internal page of that class on a simple path. At most two additional pages are endpoints. The path therefore uses at most 36 vertices.

**Return at most 16.** Strong connectivity forces each degree-two page to have one incoming and one outgoing edge. Between distinct pages of type u→page→w the distance is at most 2+d(w,u)≤18. For two of the opposite type it is at most 3 via u→w. Mixed types share a transit terminal and give distance 2. These bounds count all M(M−1) distinct ordered page pairs. Bounding the 2·132·M mixed pairs and 132·131 distinct core pairs by 35 each gives **1,226,381,220**.

**Return 17.** The unique possible length-17 geodesic forces every main-path arc forward. Any forward fan chord skipping an index would shorten it, so the other chords point back to w. Every outer page has type u→page→w, since the opposite type shortens the return to 2. Replacing each internal outer-page transit by u→w shows that deleting P preserves all core distances and core strong connectivity. Let E denote the resulting core orientation. For a fixed outer page and core vertex z the two distances, when finite, are 1+d_E(w,z) and d_E(z,u)+1. Write A(E) for their sum over z, counting missing legs as zero. Between distinct outer pages the distance is exactly 19. Hence the full score is

    19 M(M−1) + M A(E) + W(E).

The same identity holds for the exhibited deficient core with these page directions. Every main-path vertex contributes 19 to A(E) by the shortest-subpath property, giving 342 in all. For distances involving the side, replace the fan by weighted arcs u→w of length 1 and w→u of length 17. A walk in either representation translates to a walk at most as long in the other by compressing fan segments or expanding the two arcs. Testing the resulting w-to-u distance for equality to 17 enforces the return condition.

## Audit of the remaining finite maximization

The separator implementation assigns the shared C–S2 edge to the exterior. Its 15 bits cover four terminal-side edges, three edges on ABC, and four edges for each of the first two spine steps with ears. In the tail the final four steps have eight spine and C edges, plus six incidences of the last three ears. These 14 bits and the nonempty support of the four distal-page directions exhaust the remaining decisions up to positive multiplicities summing to 100.

Collapsing identically oriented copies to a representative sends walks to walks. A section that selects the scored copy lifts walks back with the same length. Thus transfer distances, each copy's score and all reachability flags are fixed within a support. Its optimum gives each type one copy and all surplus to a type with largest score. Positive multiplicities preserve the strong/deficient classification.

The tail's two directed gate distances summarize all excursions for exterior-to-exterior distances. Replacing each excursion by its transfer, or expanding a transfer to a shortest real path, proves equality of distances after shortest-path closure. For a tail vertex, split a shortest entry path at its last gate and a shortest exit path at its first gate. Conversely, concatenating the corresponding exterior and intrinsic paths realizes walks. Minimizing over the two gates therefore computes each leg exactly, including nonreachability. Keeping the best exterior score per four gate labels and exterior deficiency flag loses no competitor: all compatible tail scores depend only on those labels. Since w and u share a directed cycle, finiteness of both legs at every vertex is equivalent to strong connectivity. The sentinel 10,000 is above every finite distance here.

The separator replay covered 245,760 tail masks/supports, 38 transfer pairs with all 32,768 exterior masks each, and 8,650 surviving label contexts summed over transfer pairs. An independent triangle decomposition tried all 16 terminal-side masks and every attainable rooted A–B distance summary. At a child the two serial transit lengths add, and among parallel children the shortest transit wins. Fixing a finite minimum requires at least one attaining child, while an infinite minimum requires all transits absent. The recursion tracks this attainment and whether any vertex lacks a leg. Distinct child interiors are disjoint and their prescribed edge orientations agree at attachment, so every allowed combination glues. These rules enumerate attainable scores by induction, including repeated children. Both programs gave the following side maxima.

| Core class at return 17 | Side maximum | Maximum A(E) |
|---|---:|---:|
| Strong | 6,244 | 6,586 |
| Deficient | 6,321 | 6,663 |

Thus at return 17 every strong orientation scores at most 19 M(M−1)+6,586 M+35·132·131 = **1,269,141,220**. In the exhibited orientation vertex C is a sink. Its expanded core gives A(E)=6,663 and W(E)=134,885. BFS from every full-graph vertex gives **1,269,286,885**, also equal to the page formula. This beats both exhaustive strong-case bounds.

## Replay and formal scope

Run from this directory. The three replay text files contain fresh standard output.

```sh
clang++ -O3 -std=c++17 verify_candidate.cpp -o /tmp/c18-review
/tmp/c18-review > replay-separator.txt
python3 core_optimum.py --table > replay-dp.txt
python3 counterexample.py --full > replay-bfs.txt
python3 branch_dp.py
```

All four commands after compilation finished successfully. The last gave 106 exact small-instance comparisons. The Lean checks also passed with the following commands.

```sh
build_dir=$(mktemp -d)
export LEAN_PATH="$build_dir"
lean +leanprover/lean4:v4.34.0-rc1 -o "$build_dir/FormalTarget.olean" FormalTarget.lean
lean +leanprover/lean4:v4.34.0-rc1 -o "$build_dir/BranchWalks.olean" BranchWalks.lean
lean +leanprover/lean4:v4.34.0-rc1 CounterexampleGraph.lean
```

This is a computer-assisted disproof. Lean checks the graph hypotheses and conditional numerical separation. A kernel proof of `¬ Conjecture18` would still need the orientation score, the certified residual bounds and their graph-level transfer. The research input has no fixed tactics template.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
