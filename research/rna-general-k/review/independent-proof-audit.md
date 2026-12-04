# Audit of the peer all-k proof (`proof.md`)

**Verdict.** I found no mathematical gap. Below, each step is rewritten with explicit quantifiers. Places where the peer text compresses an argument are marked **[clarified]**. These are expository, not repairs of false claims. Human review is still required, since the host has no Lean template.

## Model and class (audited conventions)

- Alphabet {A,C,G,U}. The compatible pairs are exactly AU, UA, GC and CG. The score is the number of pairs in a noncrossing matching, and adjacent pairs (i,i+1) are allowed.
- w *uniquely designs* T if T is compatible with w and every other compatible noncrossing matching has strictly fewer pairs.
- Face tree: there is one node per target pair plus a virtual root. A face is *marked* if it contains a directly unpaired position. Degree means the number of children, plus 1 for a nonroot face.
- Admissible means: every degree is ≤ 4, every marked degree is ≤ 2, and every maximal helix has length ≥ 2.
- The degree bounds are the "m5 and m3-dot free" reading used by the C3 package (`hub_reduction.md`, line 13) and the k ≤ 2 and k ≤ 3 lanes. That this reading is the intended one is an **inherited convention, not re-derived here**.
- Short helices are not bounded. Hence the result covers every k ≥ 4 at once, and there is no least failing k.

## Construction

The construction is as in proof.md. My from-text reimplementation (`audit_check.py: construct`) agrees with the peer's `monotone_design.py` on all 22,651 targets tested.

Facts used, with proofs:

- **F1 (gray edges are heads).** A gray (A/U) letter is only assigned to the first pair of a helix.
  - If the parent is a nonroot face, it needs ≥ 2 letters from D,A,U, so it is unmarked.
  - If the parent is the root, it needs ≥ 3 letters from G,C,A,U, so the root is unmarked.
  - Helix length ≥ 2 makes the child of a gray edge an intermediate face: unmarked, one child, and that child edge is labeled D.
  - So **no marked face is incident to a gray edge**, and on any root path a gray edge that is not last is followed immediately by a non-gray edge.
- **F2 (monotone heights).** All non-gray edges in a root branch carry that branch's D. Face height h(v) is the sum of +1 for G and −1 for C over the root path. It is 0 at the root, ≥ 0 on G-branches and ≤ 0 on the single C-branch. |h| is nondecreasing along root paths and increases by exactly 1 on each non-gray edge.
- **F3 (at most one gray per height on a path).** This follows from F1 and F2. So the signed contribution of a root path at height t is in {−1,0,+1}.
- **F4 (properness).** At each face the outward letters are distinct.
  - At the root they are distinct letters of GCAU.
  - At a helix end: the incoming last pair is D (helix length ≥ 2), its return letter is D⁻¹, and the outgoing letters lie in {D,A,U}.
  - At an intermediate face: the incoming letter is in {D,A,U}, so its return letter is in {D⁻¹,U,A}, and the outgoing letter is D.

## Position heights and counters [clarified]

Let H(i) = #G − #C in w[0..i).

- For a dot in face v, H = h(v).
- For an A/U endpoint of a gray edge e = (a→c), H = h(a) = h(c). Use the open endpoint directly. For the close endpoint, the subtree of c is G/C-balanced and the opening letter adds 0.

Let b_t(i) = #A − #U over target-paired A/U positions of height t in w[0..i). Completed target pairs cancel. So b_t(i) = Σ sign(e) over gray edges e of height t that are open at cut i, i.e. that lie on the root path of the face containing the cut.

Write B(v)_t for this sum over the root path of v.

- Dot in v: vector B(v).
- U on e = (a→c): the vector is B(a) at the open endpoint and B(c) = B(a) + sign(e)·[t = h] at the close endpoint. These agree on |t| < |h|.

## Address lemma (AL)

**Statement.** If a dot in v and a U on e = (a→c) have equal height h, then B(v)_t ≠ B(a)_t for some |t| < |h|. In particular, no such pair exists when h = 0 **[clarified: at h = 0 the claim is non-existence]**.

**Proof.**

Let Γ_h be the forest on faces of height h whose edges are the gray edges of height h. These are the only tree edges joining two height-h faces, by F2.

- B restricted to |t| < |h| is constant on each component of Γ_h. Crossing a height-h gray edge changes only coordinate h.
- {v} is a singleton component by F1, while a lies in a component containing c. So v and a lie in different components.

It remains to show that x, y in different components of Γ_h have different vectors. Let b = lca(x,y).

1. **One vertex is an ancestor of the other** (say x is an ancestor of y). |h| is nondecreasing on the path x→y with equal endpoint values, so every edge on it is gray of height h. Then x and y are in the same component: contradiction.
2. **|h(b)| = |h|.** The same argument applies to both b→x and b→y: contradiction.
3. **|h(b)| < |h|.** Put t = h(b), and let e1, e2 be the distinct child edges of b toward x and y. Since |h(x)|, |h(y)| > |t|, neither x nor y is the child endpoint of a gray edge at b. By F1, after a gray child edge the path continues with a non-gray edge. By F2, after a non-gray edge |height| > |t|. So below b each path has at most its first edge gray at height t, which gives B(x)_t = B(b)_t + s1 and B(y)_t = B(b)_t + s2, where s_i = sign(e_i) if e_i is gray and 0 otherwise.
   - **One gray, one not:** s1 ≠ s2.
   - **Both gray:** the outward letters at b are distinct (F4), so one is A and the other U, and s1 = −s2 ≠ 0.
   - **Both non-gray:** a nonroot face has at most one D child, and an intermediate face has one child. So b is the root, with children G and C, and h(x), h(y) have opposite signs. That contradicts h(x) = h(y) ≠ 0, so this case is impossible. ∎

## Tie exclusion for an arbitrary competitor M (any compatible noncrossing matching with |M| = |T|)

**S1 (saturation).** Let p be the number of target pairs. Then #G + #U = p, because dots are A. Each compatible pair uses exactly one G or U. So |M| = p forces every G and U to be matched, and every C too, since #G = #C. Only As can be unmatched.

**S2 (pairs stay at one height).** Take a pair (i,j) ∈ M. Every G/C inside it is matched inside, since it is saturated and M is noncrossing. So an A/U pair of M has H(i) = H(j).

**S3 (per-height conservation).** At each height t, the number of unmatched positions equals #A(t) − #U(t). This is the same for M and for T, and for T it is the number of target dots at height t.

**S4 (minimum radius).** Suppose M matches some target dot. Choose one, d, of minimal r = |H(d)|, with partner u, a U, at height h = H(d).

- For each |t| < r, M leaves every target dot of height t unmatched. By S3 those are all the unmatched positions at t.
- So M restricted to the target-paired A/U positions of height t is perfect (by S2) and noncrossing.
- Hence those positions strictly between d and u are matched among themselves, and their A − U total is 0.
- Neither endpoint counts toward b_t for |t| < r: d is a dot, and u has |H| = r.
- So B-vectors agree on |t| < r, contradicting AL. (For r = 0, AL says no such pair exists.)

Hence M leaves all target dots unmatched. By S3 these are its only unmatched positions.

**S5 (uniqueness on paired positions).** This is the free-group/Cayley-tree argument of proof.md. Let F(G,A) be the free group on G and A, with C = G⁻¹ and U = A⁻¹. By F4 the face tree embeds in the Cayley tree. The dot-free word w' is the contour, and each embedded edge is traversed exactly twice, once in each direction.

For (i,j) ∈ M, the interior reduces to 1. So step j traverses step i's Cayley edge in reverse, and that reverse traversal is unique: it is the target partner. So M = T. ∎

## Independent computational controls (not premises of the proof)

Replay these from this job directory. The full reproduction commands are in `replay.txt`.

| Run | Targets | AL collisions | Targets with several optima | Score ≠ p |
|---|---:|---:|---:|---:|
| exhaustive, lengths 0–18 (`out_exhaustive18.json`) | 21,949 | 0 | 0 | 0 |
| random, seed 7, lengths 1–260, up to 31 short helices (`out_random.json`) | 301 | 0 | 0 | 0 |
| random, seed 2026, lengths 1–258, up to 31 short helices (`out_random2.json`) | 401 | 0 | 0 | 0 |
| control `flip` (proper, non-monotone; seed 11) | 151 | 58 | 11 | 0 |
| control `dup` (sibling gray heads both A; seed 11) | 151 | 27 | 70 | 0 |
| control `alt` (improper; lengths ≤ 14) | 2,035 | 19 | 2,020 | 0 |

The optimum counter is an independent O(n³) Nussinov count DP that branches on "i unpaired" or "i paired with k". It shares no code with the peer scorers.

The `flip` control shows that AL failing does not by itself produce a tie: some AL-failing words are still unique. So AL is sufficient, not necessary, as expected.

## Turn 2: a shorter proof of AL, kernel-checked (`DecoderAL.lean`)

**Path model.** Write the root path of a face as the word of opening letters, root first. The construction gives every such word three properties:
- (mono) all G/C letters equal the branch letter D ∈ {G,C} (F2);
- (noGG) an A/U letter is never followed by another A/U letter (F1);
- the height is ht = #G − #C.

For a path word p, B(p)_t is Σ sgn(A = +1, U = −1) over letters whose prefix height (before the letter) is t.

**Decoder lemma (`decode`).** Two mono/noGG words that do not end in A/U, have equal height, and agree on B_t for every |t| < |height| are equal.

*Proof.* Under mono, the height of every prefix is ±(number of G/C letters in it). So a word with r G/C letters and no gray ending factors uniquely into r blocks of the form [g]D, where g is an optional gray letter and D is the branch letter. Block k sits exactly at layer ±k, so B at that layer equals sgn(g_k), which recovers g_k. Equal heights give equal r and, for r > 0, equal D. For r = 0 both words are empty. ∎

**AL (`address`).** Let v be the path of a face holding a target dot. Its last edge is not gray (F1). Let q·x be the path through a gray edge x, with q ≠ v (the dot face has no gray child). If ht v = ht q, then some |t| < |ht v| has B(v)_t ≠ B(q)_t.

When ht = 0 the conclusion is unsatisfiable, so the lemma says no such pair exists. `Bacc_append_single` shows that the close endpoint, path q·x, gives the same counters at t ≠ ht q.

This replaces the lca case analysis of proof.md. The two proofs agree, but the decoder is shorter and needs no branching argument at the root.

**Kernel check.** Run `bash replay_decoder.sh`. It uses core Lean 4.34.0-rc1, the upstream pinned toolchain. Output is in `decoder_replay.txt`:
- `address` depends on [propext, Classical.choice, Quot.sound]; there is no sorry.
- Mutation controls checked by `decide`: dropping noGG (AUG vs G), dropping the non-gray ending (G vs GA), or dropping mono (GCG vs G) each gives distinct words with equal height and equal lower counters. So every hypothesis is used.

## Exact remaining bridge to an end-to-end Lean theorem

`TieAudit.unique_of_ranked` (peer file, replayed this turn: same three axioms) needs four hypotheses for the constructed w:

1. **StructureCompatible w T.** True by construction.
2. **Dots carry A.** True by construction.
3. **LocallyDistinct T w.** Upstream definition: distinct child-left letters at each node, and child-left ≠ parent-right. This is F4.
4. **RankedSeparation T w natAbs.** Take an arc (i,j) with one endpoint a T-dot and the other a U, at equal prefix height h. For each t ≠ h:

   interiorScore(i,j,t) = b_t(j) − b_t(i),

   where b_t(m) is the T-paired layer-t A − U count before m. The endpoint i contributes nothing: it is a dot, or a U at height h ≠ t. Completed target A/U arcs cancel because target pairs are equal-height. So b_t(m) = B(path of the face containing cut m)_t:
   - at a dot this is the dot's face path v;
   - at a U it is q (open endpoint) or q·x (close endpoint).

   Then `address` supplies t with |t| < |h| and a nonzero difference.

Items 1–3 and the identity in 4 are bookkeeping on the upstream `IntervalTree`: the labels are defined by recursion on `PairedOrRootNode`, and the open arcs at a cut form the root path. They are not yet formalized. The combinatorial content, the decoder and the tie exclusion, is now kernel-checked.
