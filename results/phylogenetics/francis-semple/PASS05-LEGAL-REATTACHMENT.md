# A proof candidate for Francis–Semple Conjecture 1.4

This final pass closes the remaining cases of the exact strengthened detector of PASS03, using the direct compression from PASS04. All universal steps are structural; the finite scans are not premises. The earlier tentative sibling-diamond implication is discarded (the parent of the anchor in a reduction can itself be a reticulation). A simpler necessary triple implication works without that premise.

Throughout, the displayed data are sets of rooted triples in a binary normal phylogenetic network with no near-sibling reticulations. For a genuine ordered reticulated cherry (a,b), b's reticulation r has one parent that is the literal parent of a, and the other parent q has visibility set W. A triple is displayed exactly when some switching realizes it. See [Francis–Semple, Lemma 3.2 and §4](https://www.math.canterbury.ac.nz/~c.semple/papers/FS25.pdf) for the standard original rules (W1)–(W4).

## 1. New necessary observable condition

For every exterior x outside W∪{a,b} and every c∈W, impose the implication
```
bx|c  ⇒  ax|b.
```

This holds for every genuine ordered reticulated cherry, including those whose anchor a sits just below a near-stack. In a switching realizing bx|c, the leaf b cannot attach through q. If it did, b and c would both be below q, with c on q's non-r branch because c is visible q. An exterior x either is outside q, giving bc|x, or inside the non-r branch, giving cx|b. The other branch contains only b. Neither yields bx|c. Hence b attaches on the a side, making a,b a cherry in that switching. Replacing b by a in bx|c gives ax|c. The visibility outgroup transfer of PASS03 (replace c as outgroup by b attached through q) now gives ax|b, proving the implication.

## 2. Detect the non-dominated false records

By PASS03, every false accepted record for the strengthened mask test before adding §1 has the following geometry:
- b is a tree leaf whose tree parent p has its other child the reticulation v, and p has reticulation parent h; thus h→p→v.
- t,u are the incomparable parents of h, with a the literal non-h child of t; q is the other parent of v besides p.
- Every c∈W is reachable from v, and a is outside C_v.

Here q cannot be an ancestor of u, since the resulting alternate path q⇝u→h→p→v would make q→v a shortcut. Suppose u does not dominate q. Select a root-to-q path avoiding u. In a switching retaining it, u,q are incomparable. Choose h's incoming arc from u, v's incoming arc from q, and a directed path from v to any c∈W. This is consistent with the prescribed root-to-q path: that path cannot meet h,p,v or any descendants of v, since none can reach q. Adding choices at h,v and below v cannot move u below q (no DAG ancestry) or back onto q's root path. Let z be a stable tree-path witness from the non-h branch of u. Such a leaf differs from a of incomparable t and from b, and it is outside C_v: the indegree-one suffix from u to z cannot be entered from v, and v cannot be ancestral to u by acyclicity. Thus z is an exterior label. Now b,z are below u and c is below the incomparable q, yielding bz|c. But az|b is impossible under every switching. If h enters through t, a,b group at t; if h enters through u, b,z group at u. This contradicts the necessary implication of §1 with x=z. This proof does not need c to be visible from v, only reachable.

## 3. Eliminate the dominated false records by induction

Suppose we have a nonisomorphic equal-triple pair on a minimum number of leaves and pick a genuine ordered reticulated cherry from one member. Assume the other has a false record with u dominating q, since §2 eliminates the remaining false geometry. On deleting b in the latter's mask, PASS04 shows an admissible binary realizing network obtained by suppressing p,h and coupling v to t,q, dropping the triplet-redundant u attachment and suppressing u. To recap the key reason: after pruning b the three possible v-parent positions are t,u,q; q lies below u in every switching. On any triple with one leaf under switched v, the u-attachment is reproduced by t if both exterior leaves are below u, by q if exactly one is below u, and by q if neither is below u. With zero, two, or three inner leaves, u contributes no new triplet either. The contractions preserve normality, binary tree-child structure and no-near-siblings as checked in PASS04.

Deleting genuine b from the other network gives an admissible binary reduced realization of the same restricted signature. By minimum order the two reduced networks are label-preservingly isomorphic. However, in the false network's binary realizing reduction, the parent t of a already parents v. Any genuine reattachment on the edge t→a inserts a new tree vertex g_a that parents a second reticulation, making the two reticulations near-siblings via t→g_a. This contradicts admissibility of the first network. Thus the false dominated record is impossible.

## 4. Complete reduction

Recognize ordinary cherries first (the standard triple criterion), reduce if available, and reinsert the leaf on its sibling edge. A binary tree-child network without an ordinary cherry always has an ordered reticulated cherry. Choose one in the first member and its actual W. The equal-triplet partner satisfies the same necessary strengthened mask rules of PASS03 and §1. If it were a false record, §2 or §3 would give a contradiction. Thus the ordered cherry in the partner is genuine and has the same W as the first. Delete b from both and invoke lower-order uniqueness. Reattachment uses the edge into literal a and the uniquely permissible edge head of visibility W. For the latter, allowed heads are leaves or tree vertices with two nonreticulation children. Two heads of identical nonempty visibility are comparable, since they lie in order on every root path to a common visible leaf. An internal allowed head has two distinct stable witnesses on its separate branches and no proper descendant can dominate both; a leaf has no proper descendant. Hence the head is unique. This contradicts nonisomorphism. The one- and two-leaf base cases are immediate in the admissible normal class.

The proof relies on the complete strengthened-detector classification of PASS03, the binary-compression admissibility of PASS04, and standard cherry/deletion facts spelled out in the earlier proof notes. Independent audit of the assembled lemmas is still appropriate before public closure; no finite census is used as a premise.

## Optional stronger classification: W=V_v in every false record

This is not needed above. PASS04 §2 shows that q always lies on u's side of MRCA(t,u) in the pre-pruning false network. Let x be any stable visible leaf of v. Then ax|b is absent: if v enters through p, b,x pair below p; if v enters through q, x is on the u side, and h entering through t pairs a,b whereas h entering through u pairs b,x. If c∈W were not visible v, choose a root-to-c path avoiding v. Since c differs from a,b, this path also avoids p,h and t, because the latter has only a and h as children and h leads only to p. Put h through t and v through p. Then a,x pair below t and c is outside t, giving ax|c. Visibility outgroup transfer for c would give the impossible ax|b. Thus W⊆V_v, and the prior visibility dichotomy plus nonempty W gives W=V_v.

### Elementary closure details for §4

A genuine reticulated cherry deletes three internal roles after removing b: its parent reticulation r, and both incomparable incoming parents s,q, now unary. Their surviving children are a and w (q's non-r child). Both are nonreticulate; if w is internal then w cannot have a reticulation child, by no-near-siblings between any such child and r. Thus replacing the two incoming parent edges by arcs into a and w preserves tree-child and cannot create a forbidden near-sibling adjacency (the newly exposed child a or w does not parent a reticulation). No shortcut is created because an alternate path would expand along the suppressed paths to an alternate path in the original network; arcs into retained reticulations are unchanged. All original root paths to remaining leaves are merely shortened: r had no descendant except b. For x≠b such a path uses q iff it uses w, so the reduced visibility of w is exactly W. These same observations justify ordinary cherry pruning (the suppressions end in a literal leaf). Both s and q are non-root because an incoming arc from the root to r would be a shortcut via the other parent. For the base orders, a normal reticulation would have two incomparable parents supplying their two distinct fixed-side leaf witnesses, plus a distinct fixed leaf below the reticulation, so it requires at least three leaves.

### Exact finite regression

The regression script verifies the prior complete false classification and W=V_v on all the recorded false candidates, verifies the new rule on every genuine record, and checks that every nondominated false record violates it. These are implementation tests, not premises of the proof. Complete scans of all labeled admissible networks gave:

| Leaves | Admissible networks | Genuine records, all retained | Old false records | Nondominated false records, all rejected by new rule |
|---|---:|---:|---:|---:|
| 5 | 1,350 | 1,980 | 240 | 120 |
| 6 | 39,465 | 68,670 | 10,440 | 5,400 |
| 7 | 1,582,560 | 3,124,170 | 559,440 | 293,580 |

Replay: `g++ -O3 -std=c++17 fs_final_implication_audit.cpp -o /tmp/fs_final_implication && /tmp/fs_final_implication 7`. The old, discarded universal-pairing sibling-diamond implication failed already at **seven** leaves, where it rejected 22,680 genuine records. It is not used anywhere in the proof above.
