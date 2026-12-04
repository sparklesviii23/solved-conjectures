# Independent address-lemma audit (candidate for review)

## Claim and hypotheses

Let T be any finite ordered rooted tree whose vertices have degree at most four, with marked vertices of degree at most two. Decompose edges into maximal downward paths through unmarked nonroot vertices having one child; assume each path has at least two edges. Label paths as in the construction in the sibling `proof.md`: root path heads receive G,C,A,U in order, and at a nonroot path end heads receive D,A,U in order. D is C on the root branch headed C, and G on all other root branches, including root paths headed A or U; all path edges after a head receive D. D persists on that root branch. Orient each edge away from root and call an A/U edge gray. Marked vertices represent one or more target dots.

For vertex v let H(v) be the number of G minus C edge labels on the root path. For integer t let B_t(v) be the number of A minus U gray edges on that path at height t. If v is marked and e is gray and H(v)=H(e)=h, then for some integer t with |t|<|h|, B_t(v) differs from B_t at either endpoint of e. This is a purely finite-tree statement, with no bound on size or number of short paths.

## Proof of local facts

A gray edge is the head of a path. Its child is an unmarked, nonroot, one-child vertex, since the path has at least two edges, and its sole child edge is non-gray. At its parent, a nonroot marked vertex has at most one child, whose head receives D; a marked root has at most two children, receiving G and C. Thus gray edges touch no marked vertex, and every gray edge is immediately followed by a non-gray edge on any continuation. Distinct gray children have opposite signs: the A and U labels are each used at most once.

On a root path all non-gray edges have the same label D. If D=G, the path heights are nonnegative and each non-gray edge increases height by one; if D=C, they are nonpositive and each non-gray edge decreases height by one. In either case absolute height never decreases and rises by one at every non-gray edge. A root branch starting with a gray edge is a G-branch, and its second edge is G. Consequently two gray edges on a root path have distinct absolute heights. At a nonroot vertex there is at most one non-gray child; the only root with two non-gray children assigns G and C, so their nonzero descendants have opposite signed heights.

## Distinct height components have distinct lower addresses

Fix signed h and put r=|h|. A height-h component is a connected component of the induced subgraph on vertices of height h. Its edges are exactly the gray edges connecting vertices of height h. B_t is constant across such an edge whenever |t|<r. We prove that two different height-h components have distinct vectors (B_t)_{|t|<r}.

Take vertices x and y at height h. If one is an ancestor of the other, monotonicity of absolute height makes every intervening edge gray, so x and y are in the same component. Otherwise let z be their last common ancestor. If |H(z)|=r, the two suffixes again use only gray edges, so x and y are in the same component. The remaining case is |H(z)|<r. Set t=H(z). The two suffixes first take distinct child edges. If exactly one is gray, its sign contributes +1 or -1 to B_t while the non-gray suffix contributes zero. There can be no later gray edge at height t on either suffix: the non-gray suffix immediately increases absolute height, while the gray suffix must traverse its sole non-gray continuation before any further gray edge. If both first edges are gray, they have opposite labels, so their contributions at t are +1 and -1, with no later contribution at t. If neither is gray, z must be the root and their signed nonzero final heights have opposite signs, contrary to H(x)=H(y)=h. Hence distinct components give different B_t for some |t|<r.

For r=0, every path ending at height zero has no non-gray edge, hence all such vertices lie in the root's gray component. The previous statement is then vacuous. In fact no marked vertex and gray edge can lie in the same height component: no marked vertex touches a gray edge. Thus the marked vertex and the endpoints of e lie in distinct components, establishing the claim; at h=0 this also implies that no such dot/gray-edge pair exists.

## Conversion to sequence counters

Generate the target word by placing each edge's label at its opening position, its complement at its closing position, and A at each dot. At a backbone cut, all completed target subtrees have net zero G-minus-C, so the prefix height equals H of the current face. The target-paired A-minus-U count at signed height t equals B_t of the current face: completed gray pairs cancel and each currently open gray edge contributes its opening sign. A dot's face gives its counter vector. At a gray edge's opening U, the immediately preceding cut is in its parent; at its closing U, it is in its child. These two face vectors agree at all |t|<|h|, because crossing the edge changes only B_h. This proves the claimed separation for the word, in either U orientation and for arbitrary ordering of dot and U.

## Remaining verification

This argument has not been machine checked. In particular, mapping arbitrary valid RNA dot-bracket structures to this face-tree/path model and instantiating the separately compiled ranked-separation theorem are external proof obligations. The explicit local construction and degree interpretation must agree with the trusted RNA definitions, especially for the exterior face. See `research.md` for the preceding exact controls. Reproduce the mutation control with `python3 -B obstruction_check.py`; it validates a different, deliberately weakened condition and is not a proof of this lemma.
