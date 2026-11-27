# A computational counterexample to Chordal Maximum (C18)

There is an 8,132-vertex simple 2-connected chordal graph G and an orientation D such that

    W(D) = 1,269,286,885,
    W(S) ≤ 1,269,141,220 for every strongly connected orientation S of G.

The separation is 145,665. This suffices to disprove the existence of a strongly connected maximizer. The score of an unreachable ordered pair is zero as in [Conjecture 18 and its definitions](https://arxiv.org/pdf/2303.11405).

## Undirected graph

Start with a core H. Vertices 0 through 17 form the path p0,...,p17 in that order; write w=p0 and u=p17. Add all edges from w to the path vertices, with no duplicate edges. Add A=18 and B=19 so that w,u,A,B form a clique. Add C=20 adjacent to A and B. Write S0=A and let Si=20+i for i=1,...,6. Add each Si on the edge joining its predecessor to C, that is, join Si to S(i−1) and C. For i=1,...,5 add Ei=26+i adjacent just to S(i−1) and Si. Add 100 independent vertices numbered 32 through 131 adjacent just to S5 and S6. These are all the edges of H. To form G add 8,000 independent vertices, each adjacent just to u and w. Call this last set P.

H has 132 vertices. There is an explicit construction starting at wu and attaching each further vertex to a clique of size at least two. First add p16 through p1 in reverse order. Then add A,B,C, the six spine vertices, the five ears, the 100 inner pages, and finally P. The reverse order is a perfect elimination order. Deletion of any one vertex leaves each surviving newly added vertex linked to an earlier surviving neighbor, with the initial clique providing the base. Hence G is chordal and 2-connected. CounterexampleGraph.lean proves both properties for this specific graph in the definitions of FormalTarget.lean, renumbering the main path in construction order.

## Longest return and the residual calculation

Reverse all arcs if necessary to normalize the orientation to u→w. Reversal preserves W. Every simple w-to-u path lies in one of three parts: the main fan, the side through A,B, or a single vertex of P. The longest length in the main fan is 17, and the only path attaining it is p0,p1,...,p17: once w is left, the rest of the fan is a path ending at u.

The side has maximum length 16. In a 2-tree rooted at an edge with ends x,y, an x-to-y path either uses xy or uses one child vertex and concatenates paths through its two child edges. Different child branches meet only at their gates. Thus the longest length is the maximum of 1 and the sums of the two child widths. Every spine edge with pages has width 2, including S5S6 with 100 pages. Starting from S6C of width 1, the six spine additions give width 13 for AC. The third vertex C on AB gives width 14 for AB. Including one edge from w and one to u gives at most 16, attained by choosing a longest AB path. Paths through P have length 2.

Consequently a distance d(w,u)=17 forces all main path edges forward and all nonconsecutive fan chords backward. It also forces the absence of any shorter return through the side. Every main path vertex then belongs to the same strongly connected component as w and u.

For an orientation E of H define

    A(E) = ∑_{z reachable from w} (1+d(w,z))
         + ∑_{z reaching u} (1+d(z,u)).

Include the terminal self-distances. For E with return distance 17 each of the 18 main path vertices contributes 19, by the shortest-subpath property. For outside vertices the main fan can be replaced by two weighted arcs: u→w of length 1 and w→u of length 17. This does not change any distances among w,u and the outside vertices. In the weighted graph reject an orientation if the actual w-to-u distance is less than 17. A remaining orientation is strong on H exactly when every outside vertex has both its entry from w and its exit to u finite.

The finite calculation below gives maximum outside contributions of **6,244 among strong** and **6,321 among non-strong** orientations subject to this return. Hence A(E)≤6,586 for every such strong E. There is a non-strong E with A(E)=6,663 and W(E)=134,885.

## Orientation of the witness

Orient the fan as forced above. Orient the four cross edges as u→A, u→B, A→w and B→w. Use A→B, A→C, B→C, and Si→C for i=1,...,6.

On each of the first two spine triangles use the directed cycle S(i−1)→Si→Ei→S(i−1). For i=3,4,5 reverse this cyclic order, giving Si→S(i−1)→Ei→Si. Use S5→S6. Of the 100 inner pages, orient vertex 33 as S6→33→S5, and orient every other inner page as S5→page→S6. Finally orient every vertex of P as u→page→w. Vertex C is a sink. It is the only core vertex outside the terminal component.

When all vertices of P have this forward orientation, their use between two core vertices is redundant with u→w. Each ordered pair of distinct outer pages scores 2+d(w,u). The mixed scores sum to |P| A(E). Thus for M=8,000 the witness has

    W(D) = 19 M(M−1) + 6,663 M + 134,885 = 1,269,286,885.

A separate direct BFS from every vertex of the full graph verifies the same integer.

## Upper bound for every strong orientation

Every outer page in a strong orientation is a transit from one neighbor to the other. Every finite shortest distance on G is at most 35: a simple path contains at most 32 vertices outside the two page classes, at most one *internal* page of each class, and at most two more pages as endpoints. Two internal pages of the same class would repeat one of their common neighbors.

* If d(w,u)=17, no outer page can provide w→page→u. Every outer page is forward. Removing them preserves all core distances and leaves a strong core. Its W is at most 35·132·131. The certified residual bound gives W(S)≤19 M(M−1)+6,586 M+35·132·131 = **1,269,141,220**.
* Otherwise d(w,u)≤16. Between two forward pages the score is at most 18. Between backward pages it is at most 3 via u→w, and between opposite types it is 2. There are 2·132·M mixed ordered pairs and 132·131 distinct ordered core pairs. The bound of 35 on each gives W(S)≤18 M(M−1)+2·132·M·35+35·132·131 = **1,226,381,220**.

Neither bound requires an assumption that the exhibited D maximizes W over all orientations.

## Reproducing the finite upper bound

The standalone C++ verifier, verify_candidate.cpp, uses a separator at C,S2. Its two sides are enumerated by different methods.

1. The tail excludes the shared C–S2 edge. Enumerate every orientation of its 14 non-page edges and every nonempty support of the four orientation types of a distal page (the S5S6 class). This gives 245,760 masks/supports. Represent each present type once. BFS in the original and reversed tail computes the two transfer distances between C,S2, and four distances for each interior representative. There are 38 distinct transfer pairs.
2. For each transfer pair enumerate all 2^15 masks for the outer half, which includes the shared edge. Insert the two tail transfers as weighted arcs, together with the weighted fan arcs. Floyd–Warshall gives all outer distances. Discard shortened returns. Group surviving masks by the four distances w→C, w→S2, C→u, S2→u; keep the best outer score separately for complete and incomplete reachability. Summed over transfer pairs there are 8,650 distinct four-distance contexts.
3. Combine only matching halves. For an interior vertex x take the minimum of the two possible entry lengths, going via C or S2, and likewise for exit. Every shortest walk has a last entry gate and a first exit gate. Conversely, any proposed gate route is an actual walk, including when a weighted transfer is substituted. This proves both inequalities behind the minimum rule. Either missing leg flags deficiency. The outer-half flags include every non-fan vertex outside the tail.
4. A page type's terminal distances and reachability do not depend on its positive multiplicity: collapse copies of identical orientation onto one representative; conversely choose a section containing the specified scored copy. The number of reachable score terms per representative is therefore fixed. For a support of size h the score is maximized by placing all 100−h surplus copies in its best type. This covers every multiplicity distribution for the maximization, in both reachability classes. All computations use integer lengths; the sentinel 10,000 exceeds every finite length encountered.

Run:

```sh
clang++ -O3 -std=c++17 verify_candidate.cpp -o /tmp/c18-verify
/tmp/c18-verify
python3 counterexample.py --full
```

The verifier returns 6,244 at (outer mask 6563, inner mask 4915, support 9, surplus type index 1) and 6,321 at (26179,273,9,0). counterexample.py expands both witnesses and checks the core scores by ordinary full-graph BFS. For the strong residual witness it obtains A=6,586 and W=133,593. W for this particular core orientation is not used as an upper bound.

An independent calculation splits at **each** rooted triangle instead of C,S2. In branch_dp.py each edge summary records the intrinsic directed distances in both directions; one is 1. In series, the distances through the common child add. In parallel, the shortest reverse transit is the minimum over branches. The program enumerates feasible child summaries, rejects values shorter than the selected parent summary, and tracks whether equality was attained when the reverse distance is finite. The four exterior entry and exit lengths at the parent gates determine those of the child vertex by taking the two gate minima. The recurrence adds the child's score and both child-subtree scores, tracking deficiency as a Boolean. Induction on the number of child triangles proves exactness: every orientation induces these summaries, and independently chosen child orientations glue on their fixed gate arcs to realize them. Run:

```sh
python3 branch_dp.py
python3 core_optimum.py --table
```

This second program gives the same two maxima. The first command independently compares the recurrence against full orientation enumeration for all rooted shapes with 1–4 additional vertices at their widths and at width plus one (106 comparisons).

## Formal verification scope

CounterexampleGraph.lean kernel-checks the explicit graph's looplessness, symmetry, chordality, 2-connectivity, and the last strict numerical separation. The finite upper bound is a reproducible computer-assisted enumeration, independently checked by the second algorithm. The complete disproof has not been compiled as a Lean theorem of type `¬ Conjecture18`. To check the Lean portion:

```sh
build_dir=$(mktemp -d)
export LEAN_PATH="$build_dir"
lean +leanprover/lean4:v4.34.0-rc1 -o "$build_dir/FormalTarget.olean" FormalTarget.lean
lean +leanprover/lean4:v4.34.0-rc1 -o "$build_dir/BranchWalks.olean" BranchWalks.lean
lean +leanprover/lean4:v4.34.0-rc1 CounterexampleGraph.lean
```
