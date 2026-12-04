# A design for every motif-free target with minimum maximal helix length two

**Theorem.** In the four-letter Watson–Crick maximum-pair model with adjacent pairs permitted, every finite noncrossing target avoiding m5 and m3-dot and having no maximal helix of length one admits a sequence for which it is the unique maximum-pair fold. The number of maximal length-two helices is unrestricted. In particular the answer is yes for every k ≥ 4, and there is no least failing k.

## Construction

Use the rooted tree of faces: its edges are individual target pairs. The virtual exterior face is the root. A face is marked if it contains any directly unpaired positions. The hypotheses say that the undirected degree of every face is at most four, and the degree of any marked face is at most two. A maximal helix is a path of pair edges, continuing across an unmarked nonroot face with exactly one child. Every such helix has length at least two.

Label each pair edge by the letter at its opening endpoint; the closing endpoint gets the complementary letter. Call an edge labeled A or U gray. Put A at every target-unpaired position. Assign a direction letter D, either G or C, to each root branch, and inherit it throughout that branch. Use the following algorithm in any fixed child order.

* At the root give the heads of its outgoing helices the first needed distinct letters in the list G,C,A,U. A root helix headed C has D=C; every other root helix has D=G.
* At the end of a nonroot helix give the heads of its outgoing helices the first needed letters in the list D,A,U.
* After the head of every helix, label every remaining pair of that helix D. In particular its last pair is D, even when its head is gray.

There are enough letters in each list by the degree bound. At a nonroot marked terminal face there is at most one outgoing helix, so its head, if any, is D. A marked root has at most two children, both non-gray. Every gray edge starts at an unmarked face and ends at an unmarked intermediate face of its helix, with a non-gray continuation. Consequently no marked face is incident to a gray edge.

At each face all incident letters directed away from that face are distinct. At a helix end the returning direction on the incoming edge is the complement of D and does not occur in D,A,U. At an intermediate face the single next D is different from the inverse of the preceding D or gray letter. This also establishes properness for saturated targets. The empty target and the all-unpaired target are covered by the same construction.

## Distinguishing a dot from a U

For each backbone cut let h be the prefix number of Gs minus Cs, starting at zero. At a face v the same height is obtained by summing the increments G=+1, C=−1, A=U=0 of its outward root path. Complete target subtrees have zero net G minus C, and dots do not change h. Thus a dot's prefix height is its face height. The two endpoints of any gray edge have its common height. Along a root path the absolute height is nondecreasing. All non-gray edges on that path have the same direction D and increase the absolute height by exactly one.

For a backbone cut i and signed integer t, define b_t(i) as the number of As minus the number of Us **among target-paired A/U positions of height t strictly before the cut**. In particular a target dot contributes nothing. This statistic is defined from the prescribed target and word. The proof will use it only at heights where pairing has already been forced for any putative competitor.

Each completed target gray edge of height t contributes zero to b_t. Each currently open such edge contributes +1 if its opening letter was A and −1 if it was U. Thus b_t reads off the signed gray choices on the active root path. Between successive gray edges the path takes at least one non-gray edge, so those gray edges have strictly increasing absolute heights. At a cut immediately before either endpoint of a gray edge at height h, the counters at |t|<|h| agree for the two endpoints: including the current edge cannot change those counters. This permits us to represent the U by either endpoint face of its gray edge.

**Address lemma.** A target dot and a U at the same signed height h have different vectors of counters (b_t) over |t|<|h| immediately before their positions.

To see this, consider the connected components of the height-h subgraph of the face tree. At this height the only edges joining two vertices are gray. A dot belongs to a singleton component, since no marked face is incident to gray. A U belongs to an edge in a nonsingleton component. The lower-height vector is constant on each such component. We show that different components have different vectors.

Choose a vertex from each component and let b be their last common ancestor. If one vertex lies on the other's root path, equality of final heights forces the intervening edges all to be gray by monotonicity of absolute height, so the two vertices are in the same component. The same holds if the paths diverge at b already at the final absolute height. Otherwise let t=h(b), so |t|<|h|, and consider the two distinct child edges at b. If one is gray and the other non-gray, the gray path adds +1 or −1 to b_t there while the other adds nothing. The non-gray child increases the radius immediately, and the gray child is followed by a non-gray edge before it can branch again. Neither path can take another gray edge at t. If both child edges are gray, they have opposite labels A and U, hence add different signs to b_t. Finally, two distinct non-gray children are possible only at the root, with directions G and C, and their descendants at nonzero height have opposite signs. This proves the claimed injectivity at fixed signed height. At radius zero there is just one component, since a root path ending at zero contains only gray edges.

## Excluding every competing maximum matching

Suppose the target has p pairs. Its constructed sequence has equally many Gs and Cs, and exactly p letters in total of types G and U. Every compatible pair uses exactly one of these p positions. The target attains score p. Any tying noncrossing matching must saturate every G and U, and therefore every C as well. Its only unmatched letters are As.

Inside any competitor pair all Gs and Cs match internally by saturation and noncrossing. Hence the endpoints of every competitor A/U pair have the same signed prefix height h. At each individual height the number of unpaired As is fixed: it is the number of As there minus the number of Us there. The target realizes these counts by its dots.

If some target dot is paired in a tying competitor, choose such a dot at minimum absolute height r. At each smaller absolute height, all target dots remain unpaired. The fixed count at each signed height implies that *every other* A there is paired. Thus all target-paired A/U positions at any t with |t|<r are matched by the competitor to other such positions at the same t.

Apply this to the competitor pair between the chosen dot and a U. Both endpoints have the same signed height h, with |h|=r. Strictly between them, all target-paired A/U positions at each lower t are matched internally by noncrossing, in pairs of opposite letters. Their total contribution to b_t is zero. Neither endpoint contributes to that lower counter either, so the vectors before the two positions are identical, whichever endpoint comes first. This contradicts the address lemma. Hence every target dot remains unmatched. Since the total number of unmatched positions is fixed, the competitor is perfect on exactly the target-paired positions.

For completeness, on that retained subsequence the original perfect matching is unique. Take the free group on generators G,A, with C,U their respective inverses. Map each face to the group element spelled by its outward root path. A nonempty simple path in the tree spells a reduced nonempty word: at a common vertex, the reverse of the arrival direction and the departure direction are distinct outward letters by properness. The face tree thus embeds in the Cayley tree. Its backbone contour traverses each embedded edge exactly twice, in opposite directions. In any noncrossing perfect matching, the word strictly inside a matched pair freely reduces to the identity. Its endpoints must traverse the very same Cayley edge in opposite directions in the fixed contour. Those two traversals are exactly the original target endpoints. This forces every retained pair and proves the theorem.

The construction and the argument do not assume ordinary level separation. A dot and a gray pair may have the same h; it is their history of lower-radius gray choices that distinguishes them. The proof uses no finite computation as a universal premise. An executable construction and independent folding controls are supplied separately for human review.

## Replay and collision control

Run `python3 -BIS verify_monotone.py` from the job directory. The executable construction is `monotone_design.py`. It parses the tree and assigns letters in linear time and space. The numerical checks reuse the archive's exact noncrossing fold counters. All admissible dot-brackets through length 18 are checked by a left-anchored interval DP, with direct enumeration on the smaller inputs and additional right-anchored DP controls on branching examples. The replay verifies the signed counters from the raw sequence and target alone.

For a concrete collision take `(())(())((((.))))(((((())(())))))`. The construction gives `GGCCCCGGAGGGACCCUUGGGGGCCAGCUCCCA`. Position 13 is a target dot and position 29 is a U. They have the same signed height 3, but b₀ is +1 before the dot and −1 before the U. The signed branch information distinguishes them even though its parity would agree. Both fold counters find exactly one optimum, with 16 pairs.

This distinction also explains why the published ordinary nonseparability obstruction for minimum helix length two does not obstruct the present construction. [Boury et al., Proposition 3](https://link.springer.com/article/10.1186/s13015-025-00278-6)
