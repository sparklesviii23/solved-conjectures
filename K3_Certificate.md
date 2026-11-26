# A counting certificate for Fischer's conjecture at k = 3

Let T and U be distinct labelled unrooted binary trees on the same n leaves. Write s_V(f) for the binary parsimony score on V. This certificate compares the two trees on the reference alignment s_T(f)=3. All charges below count complementary characters once. The original margin is twice the resulting difference.

The certificate below handles rivals U with no shared cherry with T. The existing shared-cherry recurrence in [Counting_Proof.md](../frontier/Counting_Proof.md) supplies the induction once the smaller leaf counts are resolved. The original 15-leaf result was reported as a pass. Only a sample of its ledger survives.

## Negative charge

An optimum extension on U with score one or two has at least one changed edge whose split is absent from T. If every changed edge displayed a split in T, taking the exclusive or of those splits on T would realize the same character at a score at most two. A split and its complement represent the same class of characters here.

Write d for the number of internal U splits absent from T, equal to the number of internal T splits absent from U. An optimal set of changed edges is a matching. For every missing U edge e, at most 2n-8 second edges are nonadjacent to e and different from e. The score-one character of e adds two units only when its T score is three. In that case at least n-11 tip flips increase the T score, using the weighted-deficit bound in the handoff. At most four of those flips had already been ruled out by adjacency to e. Thus the score-one charge increases the baseline by at most max(0,17-n) per e. Two nonadjacent missing internal edges occur twice in this charge. Missing edges form a subcubic forest with d edges and at most floor(3(d-1)/2) adjacent pairs. For a connected component with e edges, the number of adjacent pairs is e-1 plus the number of degree-three vertices, which is at most floor((e-1)/2). Summing gives the stated upper bound. Consequently the total negative charge is at most

\[
d(2n-8+\max(0,17-n))-\max(0,\binom d2-\lfloor3(d-1)/2\rfloor).
\]

The subtraction only uses pairs of internal edges. The preceding extra deletion only ruled out pendant second cuts.

## Positive charge with unique ownership

For each missing split e of T, start from its split character and flip two different tips. Initially consider only tip parents outside the endpoints of e and their neighbors. Reject pairs with the same or adjacent parents. Also reject a pair if some vertex is adjacent to both parents and to an endpoint of e.

The resulting extension has three changed edges. To see why it is the unique optimum, let S be a nonempty connected set of internal vertices to flip. Its boundary has |S|+2 edges. If at most one changed edge lies on its boundary, flipping S strictly increases the cost. If there are two boundary changes, their endpoints in S are neither equal nor adjacent, so |S|≥3 and again the cost increases. If there are three, the only remaining potentially nonpositive case is |S|≤4. With three pairwise nonadjacent endpoints, the only such connected tree is a four-vertex star with those three endpoints as leaves. The third rejection excludes that star. An arbitrary disconnected flip is the sum over its connected components. The unique optimum therefore identifies e as its only internal changed edge and prevents double counting.

## Positive charge with fractional ownership

For each candidate e and each pair of tips i,j, compute the T score of that two-tip perturbation. Keep every pair for which the score is three. Let m(f) be the number of internal edges e for which a perturbation produces f. For fixed e, distinct tip pairs give distinct character classes when n>4. Give each appearance weight 1/m(f). The sum of the weights of any character over missing edges is at most one. All uniquely owned patterns from the first method still have weight one, so the larger of the two lower bounds on each edge is valid.

In the following bounds, let W(i,j) be this weight, or one for eligible pairs and zero for the rest in the first method. For any fixed subset of first tips, let W(i) be the sum of the weights of allowed pairs incident at i. The replay uses integers by multiplying every weight by the least common multiple of all multiplicities on the given reference shape.

### Rival split score two

A gain tip increases the U score by one. The two-tip perturbation reaches score four only if both tips are individually gains. Denote the number of nonincreasing tips by w. For any chosen optimum with q pendant cuts, w≤7-q. When e is a broken cherry, its minority tips give an optimum with q=2 and both are nonincreasing. For general e it is safe to set q=0.

After a gain at i, adding its pendant edge gives an optimum of score three. Old nonincreasing tips remain nonincreasing by the one-tip Lipschitz bound, and the inverse flip at i is also nonincreasing. The handoff bound gives at most 11-(q+1) nonincreases for this new optimum. Each gain tip thus conflicts with at most 9-q-w other original gain tips. A conflict is a pair of gain tips whose joint flip fails to reach four. For g selected gains, at most floor(g(9-q-w)/2) allowed pairs can conflict.

### Refinement at one or two units of message loss

Use the signed weights and messages of [Counting_Proof.md](../frontier/Counting_Proof.md). Each uncut component with j cut incidences has weighted nonincrease count 2j minus its total vertex loss. An isolated cut leaf counts its incoming two. Across the full tree the total loss is eight minus the weighted nonincrease count. The only positive losses at internal vertices are one, attained with incoming triples (1,0,0) and (1,1,0). A gain tip lies on an edge with zero messages both ways. A lossless vertex on any such edge has zero messages both ways on all its edges. A marked port has no such edge. Consequently a component with gains must have a loss, and when it has one loss all gain tips lie in the two zero-message branches from the vertex with input (1,0,0).

For gain parents in the same such component, the minimum original boundary weight over connected sets containing their path is |P|+2, less one if the path contains the unique loss vertex. Here |P| is the number of internal vertices on that path, including its endpoints. To compute the minimum, independently minimize over each branch off the path, contributing 1 minus its incoming deficit. After the two tips flip, an improving connected set must contain both parents. If it contains only one, that set already cannot improve after the corresponding single gain. A conflict therefore occurs precisely when the original minimum boundary weight is below four. This yields a conflict between two tips with the same parent and possibly between a tip at the loss vertex and one or two tips at the adjacent parent in its other zero branch. With two such adjacent tips there are exactly three gain tips in the component, forming a triangle. In all other cases the conflicts form a matching, since the exceptional edge connects two parents with just one gain tip each. With gains in different old components, conflicts are impossible: after adding one gained pendant cut, all messages into the other component from old cuts are still two, and the data within that component remain unchanged.

When w+q=7 there is just one loss, and all n-w gain tips lie in one old component. For the n in this certificate there are more than three gains, so the conflict graph is a matching. All tips of the other color are nonincreasing. When q=0 and w=6, either all gains have one color, or the weighted nonincrease count equals six and there are two loss-one components with gains. In the latter case both old cuts are internal, so the three old components lie in a path. The middle component has two ports and one loss; the two ends together have two ports and one loss. Each color therefore has exactly three neutral tips. A conflict triangle requires a color class of size six, because each color's gaining tips occupy a single component and there are three nonincreases. These constraints yield the overlap and conflict terms in the unique-ownership and fractional-ownership replays.

### Direct rival profiles

An additional exact profile uses all unlabeled rival shapes. Any character of score s has a certificate consisting of s changed edges of an optimal extension. Exclusive-or of the splits reconstructs its character class. For s=2, enumerating all pairs of edges and keeping the characters with exact score two thus covers all cases. The profile records, for each oriented state-class size and each count of nonincreases by color, the maximum number of conflicts. Types which never occur need not be considered. The fractional checker enumerates the possible sensitive sets on T's labelled split and subtracts the smaller valid conflict bound from the combined weight on the remaining gain pairs. Relabelling all tips of the caller does not affect the profile statistic. Optional grouped profiles additionally fix the rival cherry count.

For s=3, enumerate triples of cuts and retain characters of exact score three. For each color-pair type (00, 01, 11), tabulate counts of two-tip perturbations whose scores reach four and five. Keep coordinatewise minima. For any fixed profile, the sum of the smallest that many candidate weights in each color-pair type is a lower bound, including zero weights. Applying this separately to the four and five thresholds is valid because the score-five pairs contribute once to each threshold.

The profile generator uses a bit-parallel Fitch recurrence for all zero-, one- and two-tip perturbations simultaneously. During replay it checks an entire perturbation batch with an independent scalar Sankoff recurrence every 257th retained candidate, or for every candidate at n=8. Trees are generated by inserting leaves on every possible edge and canonicalizing the unlabeled shapes. This is independent of the reference shape generator, which uses the unique leaf-balanced centroid vertex or edge and rooted subtrees.

### Other rival split scores

An initial score s permits a first-tip change d in {-1,0,1}. From score s+d, the second tip's signed margin above three is s+d-2 minus the tip message. The weighted deficit bound is 4(s+d) minus one when n>4(s+d). The excluded inverse first tip has known message 1+d. Thus for each such first tip p the sum of positive weighted margins over second tips is at least

\[
\max(0,(s+d-2)W(p)-(4(s+d)-[n>4(s+d)]-1-d)).
\]

The score-three case uses at least n-11 first gains, and the stronger fractional checker also uses at least n-6 nondecreases. It adds a neutral baseline over the required nondecreases plus an independent lower bound on the gain increment. The score-four case uses the n-8 nondecreases, and the score-five case allows every first tip. Halving a sum over ordered tips gives a lower bound for unordered pairs. From s≥6 every allowed pair has margin at least one.

## Finite comparison

Every cherry of T is missing from U. For a fixed d, add the lower bounds on those cherry splits and on the d-c(T) least favorable remaining splits. If this exceeds the negative upper bound, the margin is strictly positive for every rival represented by that row. Verification uses all feasible d and each unlabeled T shape. The mixed certificate first uses the unique-ownership bound, then the fractional bound on the remaining shapes.

| Leaves | Reference shapes | Unique-ownership pass | Additional fractional passes | Remaining after these runs |
|---|---:|---:|---:|---:|
| 17 | 1,132 | 82 | 1,050 | 0 |
| 18 | 2,410 | 1,251 | 1,159 | 0 |
| 19 | 5,098 | 4,814 | 284 | 0 |
| 20 | 11,020 | 11,016 | 4 | 0 |
| 21 | 23,846 | 23,846 | 0 | 0 |

Sample replay from the project root:

```sh
clang++ -std=c++17 -O3 research/score_two_profiles.cpp -o /tmp/fischer_profiles
/tmp/fischer_profiles 17 > research/score_two_profiles_17.txt
/tmp/fischer_profiles 17 --three > research/score_three_profiles_17.txt
python3 research/k3_cherry_credit.py 17 18 19 20 21
python3 research/k3_ambiguous_credit.py 17 --profiles research/score_two_profiles_17.txt --triples research/score_three_profiles_17.txt
python3 research/k3_ambiguous_credit.py 18 --profiles research/score_two_profiles_18.txt
python3 research/k3_ambiguous_credit.py 19
python3 research/k3_ambiguous_credit.py 20
```
