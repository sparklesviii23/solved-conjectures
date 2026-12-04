# Adversarial review of the all-k candidate

Reviewed: `proof.md`, `TieAudit.lean`, `tie_audit.md` (read-only).
Verdict: **no gap or counterexample found.** Every step below was rechecked from scratch. Steps
marked [M] are manuscript-level (checked by hand, not formalized). Steps marked [L] are
machine-checked: Lean `TieAudit.unique_of_ranked` (rerun by me, only standard axioms) on top of
the upstream library at base commit bf7541f, which I did not re-audit.
Status: an independently checked manuscript proof. It is not a formal end-to-end theorem.

## 0. Class and conventions (checked against upstream `RNA/Motifs.lean`, `RNA/Helix.lean`)
Face tree: the root is the exterior face. Each target pair (i,j) is an edge to the face it closes.
`pairedDegree(root)` = #children, and `pairedDegree(nonroot)` = #children+1. MotifFree means
pairedDegree ≤ 4 everywhere, and pairedDegree ≤ 2 at every face holding a dot, **root included**.
Stacking means (i,j),(i+1,j−1) ∈ T, i.e. the face of (i,j) is unmarked with exactly one child. A helix
never continues through the root. The model allows arcs with any span ≥ 1 and pairs only by
complement (A–U, C–G). Uniqueness is strict (`UniqueDesigns`). The candidate's `admissible`
test, the archive's `classify`, my `indep_check.admissible` and the upstream Lean predicates all
use this same convention. The number k of length-two helices plays no role anywhere.

## 1. Structural facts [M]
Call a face an *end* if it is the root, marked, or does not have exactly one child. Otherwise it is
*intermediate*. Child edges of end faces are helix heads; the child edge of an intermediate face
continues the helix.
* S1 (letters suffice). Root: ≤ 4 children use G,C,A,U. Nonroot end: ≤ 3 children use D,A,U.
* S2. Helix length ≥ 2 means a head's child face is intermediate. So a gray edge (A/U, only heads
  can be gray) ends at an unmarked intermediate face, whose unique child edge is labelled D.
* S3. A gray head is the 3rd or 4th root child, or the 2nd or 3rd child at a nonroot end. In each
  case the parent face has pairedDegree ≥ 3, so it is unmarked.
  With S2: **no marked face touches a gray edge.**
* S4. In a root branch, every non-gray edge carries the branch letter D. This is true for nonroot
  heads (taken from D,A,U), for intermediate edges (D), and for root heads (G/C with D equal to it,
  or gray with D = G).

## 2. Local distinctness [M]
Outward letters at a face are its children's opening letters plus the complement of its parent
label (upstream `LocallyDistinct`). At the root they are distinct by S1. At a nonroot end, the
parent edge is the last pair of a helix of length ≥ 2, so it is labelled D. The up-letter D̄ is not
in {D,A,U}. At an intermediate face the parent label is L ∈ {D,A,U}, or for root heads
L ∈ {G,C,A,U} with matching D. The child is D ≠ L̄ in every case (if L = D then D ≠ D̄; if L is
gray then L̄ is gray).

## 3. Heights [M]
Weights: G = +1, C = −1, A = U = 0. Prefix height at a cut inside face v equals the sum of edge
weights on the root path of v, because closed subtrees and dots have weight 0. So a dot has its
face's height, and both endpoints of a gray edge have the height of its parent face (= its child
face). By S4, |height| is nondecreasing along any root path and every non-gray edge raises it by
exactly 1. By S2, gray edges on a root path are separated by non-gray edges, so a path has
**at most one gray edge at each height**.

## 4. Counters [M]
b_t(cut) = #A − #U among target-paired A/U positions at height t before the cut. Closed gray
edges cancel. So b_t is ±1 (or 0) according to the unique gray edge at height t on the root path of
the cut's face, if there is one. For a U on gray edge e = (x→y) at height h, cuts in x and in y give
the same (b_t) for |t|<|h|, since e itself has height h.

## 5. Address lemma [M]
**Claim.** Let a dot be in face v and a U be on gray edge x→y, both at signed height h. Then
(b_t)_{|t|<|h|} differs between them.

**h = 0.** If the root is marked, it has ≤ 2 children, both non-gray (G,C), so there is no U at
height 0. If the root is unmarked, the height-0 faces are the root and the children of root gray
heads, which are intermediate and unmarked (S2). So there is no dot at height 0. The case is vacuous.

**h ≠ 0.** v ∉ subtree(x): the path x→v would stay at |h|, so it would consist only of gray
edges, so it is a single gray edge into v, which contradicts S3. x ∉ subtree(v): every edge leaving
v is non-gray (S3) and raises |height|. Let b = lca(v,x) be a proper ancestor of both, with
t = height(b). If t = h, the same argument shows v is adjacent to a gray edge, which is impossible.
So |t|<|h|. The common root→b path has no gray edge at height t: such an edge would have to be the
last edge into b, but b has ≥ 2 children, so b is not intermediate. Let c₁ and c₂ be the distinct
child edges of b toward v and x.
* One gray, one not: that path gets ±1 at t. The other rises immediately and never returns to t.
* Both gray: the letters at a face are distinct, so they are A and U, with opposite signs.
* Both non-gray: only possible at the root, as G and C. But then the signs of the heights of v and
  x differ, which contradicts equal signed h.

Every case distinguishes the vectors. ∎

### 5′. Second proof via a path decoder (turn 2; combinatorial core machine-checked)
Write the root path of a face as its word of opening letters. Call a word *D-valid* if:
- all its non-gray letters equal D;
- no two gray letters are adjacent;
- it is empty or ends in a non-gray letter.

**`Decoder.decode`** [L, `Decoder.lean`, core Lean, standard axioms only]: a D-valid word is
determined by its height h and its counters ctr_t for |t|<|h|. Proof: a valid word splits uniquely
into |h| blocks [D] / [A,D] / [U,D], and block j is the only one read at height ±j. Its counter
there is 0 / +1 / −1.
**`Decoder.address`**: distinct valid words of equal height differ in some ctr_t with |t|<|h|.

The address lemma then follows from three tree facts [M]:
* **T1.** The root path of a marked face v, and of the parent face x of a gray edge, is valid.
  - Non-gray letters equal D: S4.
  - No adjacent grays: S2.
  - Ends non-gray: v and x are root or end faces, and the parent edge of a nonroot end face is the
    last pair of a helix of length ≥ 2, hence labelled D.
* **T2.** v ≠ x (S3).
* **T3.** b_t at the dot's cut equals ctr_t(path v), and at the U's cut equals ctr_t(path x) for
  |t|<|h| (§4).

Python control: runs/tree_facts_replay.txt. 71,401 targets (exhaustive to length 20, plus 400
random) satisfy T1–T3 and the conclusion. The mutations fail exactly at a Decoder hypothesis:
M1 → T1, M2 → T2.

## 6. Instantiating the formal certificate [M→L]
Take d < u, or u < d. Then b_t(before hi) − b_t(before lo) equals the contribution of lo plus the
strict-interior count. lo contributes nothing at t ≠ h: a dot is excluded, and a U lies at height h.
Upstream `prefixBalanceAt` is the after-prefix, which equals the before-prefix at A/U positions,
and only those carry charge. So §5 gives exactly `RankedSeparation T W (rank = |·|)`. Combined with
§2 and "dots carry A", `unique_of_ranked` gives `UniqueDesigns W T` [L].

I also re-derived the hand argument that the Lean file formalizes:
* Saturation: |G|+|U| = p, and each compatible pair uses exactly one G or U.
* Equal-height A/U competitor pairs.
* Per-height count of unpaired positions.
* Minimum-radius induction.
* Cayley-tree uniqueness on the retained positions. This uses the free group ⟨G,A⟩; a locally
  injective map from a tree to a tree is injective, and the contour traverses each edge exactly
  twice.

I found no gap in any of these.

## 7. Attack log (all negative)
* Exterior-loop convention: matches the upstream Lean (§0). A laxer convention, with the root
  exempt from m3*, is **not** the problem class.
* Marked root with gray child: impossible (S3).
* Gray chains at one height: impossible (S2).
* Same-height dot and gray U in different root branches with the same D: separated at lca = root by
  the gray/non-gray or A/U case.
* C-branch (negative heights): symmetric. A and U heads are not reversed there, and none of the
  cases needed the sign.
* Mutations (indep_check.py):
  * M1 (C-head continued by G): two optima on `(())(())`. Local distinctness fails.
  * M2 (gray head out of a marked face): two optima on `((.(())))`. The certificate fails. This
    shows S3 is essential.
  * M3 (dots = U) and M4 (order D,U,A): no failure found. They are harmless variants, not controls.

## 8. Unformalized steps (what an end-to-end Lean proof still needs)
1. Construct the labelling on upstream `SecondaryStructure` / `PairedOrRootNode`, and prove S1
   from `MotifFree`.
2. S2/S3 from `MaximalHelix` length ≠ 1. This needs the helix/face correspondence of §0.
3. `LocallyDistinct` (§2).
4. Face-height lemma and at most one gray edge per height on a root path (§3–4).
5. Address lemma. **Combinatorial core done in turn 2** (`Decoder.address`, §5′). What remains:
   T1–T3 on upstream trees, and the translation to `interiorScore ≠ 0` (§6). The h = 0 case and
   the lca case split are no longer needed: `decode` covers both.
6. Trust in the upstream oleans: I reran `lean TieAudit.lean` against the existing build. I did not
   rebuild upstream from source.

## 9. Replay
* `python3 -BI indep_check.py 22 600 2`, output in runs/indep_replay.txt.
  * Exhaustive census: 228,162 admissible targets of length 0–22, including the empty and
    all-dot targets.
  * Grammar equals a brute-force filter for n ≤ 12.
  * My own count through length 18 is 21,949, which agrees with the candidate's census.
  * 600 random targets up to length 220, with ≤ 33 length-two helices.
  * Each target is checked for local distinctness, the rank-|h| certificate, and exactly one
    maximum fold (exact counting DP).
* `python3 -BI stress.py`, output in runs/stress_replay.txt. 42 targeted targets up to length 280,
  with 56 length-two helices and 722 equal-height dot/U rows.
* Lean rerun: runs/tie_audit_rerun.txt.

These finite checks only test the analytic argument; they are not premises of it.
