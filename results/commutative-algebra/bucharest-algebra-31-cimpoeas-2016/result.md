# ALGEBRA-31: Cimpoeaş, Conjecture 1.7 (arXiv:1601.00261)

**Status: DISPROVED** for every m ≥ 3 (infinitely many n for each m, smallest n = 14 at m = 3), by an elementary
facet argument. **PROVED** in some residue classes (n = p(m+1)+d): d = 1 for m = 3, 4, 5, 6 and d = 2 for m = 6, every
p ≥ 2, through a recursion n → n + m + 1 (Theorem C) and SAT base cases. Complete answer for m = 3: true iff n ≢ 2 (mod 4).
**OPEN:** d = 2 for m = 4, 5 (one case each: n = 17, 20), d = 3 for m = 6, and 1 ≤ d ≤ ⌊m/2⌋ for m ≥ 7.
Hand proofs and computer checks below; not peer reviewed.

## Statement (source, read from papers/1601.00261.txt)

K a field, S = K[x_1, …, x_n]. The m-path ideal of the n-cycle is
J_{n,m} = (x_1x_2⋯x_m, x_2⋯x_{m+1}, …, x_{n−m+1}⋯x_n, x_{n−m+2}⋯x_nx_1, …, x_nx_1⋯x_{m−1}): the products of m
cyclically consecutive variables. The path ideal I_{n,m} of the line uses only the first n − m + 1 of them.

- ϕ(n, m) = n + 1 − ⌊(n+1)/(m+1)⌋ − ⌈(n+1)/(m+1)⌉ = depth(S/I_{n,m}), and source [5] proves sdepth(S/I_{n,m}) = ϕ(n, m).
- ψ(n, m) = n − ⌊n/(m+1)⌋ − ⌈n/(m+1)⌉ = ϕ(n − 1, m) = depth(S/J_{n,m}).
- Source Theorem 1.4: ϕ(n, m) ≥ sdepth(S/J_{n,m}) ≥ ψ(n, m).
- **Conjecture 1.7:** for any n ≥ 3(m + 1) + 1, sdepth(S/J_{n,m}) = ϕ(n, m).

The text layer drops the floor/ceiling brackets. The reading above is forced by the source's own formulas:
pd(S/I_{n,m}) = 2(n−d)/(m+1) for n ≡ d, 0 ≤ d ≤ m − 1, and (2n−m+1)/(m+1) for d = m (He–Van Tuyl), gives
depth = n − pd = the expression above. The cycle formula pd(S/J_{n,m}) = 2p+1 (d ≠ 0), 2p (d = 0), p = ⌊n/(m+1)⌋
(Alilooee–Faridi) gives ψ, and the source states ψ(n, m) = ϕ(n − 1, m), which holds with this reading.

Notation used below: n = p(m+1) + d with 0 ≤ d ≤ m. Then

- ϕ(n, m) = p(m−1) + d for 0 ≤ d ≤ m − 1, and p(m−1) + m − 1 for d = m;
- ψ(n, m) = ϕ(n, m) for d ∈ {0, m}. This is source Corollary 1.5, which already settles these residues;
- ψ(n, m) = ϕ(n, m) − 1 for 1 ≤ d ≤ m − 1. Only these residues are open, and the conjecture asks for the upper value.
- ϕ(N + m + 1, m) = ϕ(N, m) + m − 1 for every N ≥ 0.

For m = 2 this is Conjecture 1.12 of arXiv:1411.0624, proved in ../ALGEBRA-30/result.md.

## Definitions used

- D(n, m) = the subsets of Z_n with no m cyclically consecutive elements. These are the faces of the Stanley–Reisner
  complex of J_{n,m}. P(N, m) = Ind_m(path) = the subsets of {1, …, N} with no m consecutive elements (faces for I_{N,m}).
- HVZ (Herzog–Vladoiu–Zheng, source ref. [10]): for a simplicial complex Δ, sdepth(S/I_Δ) ≥ k holds iff Δ is a disjoint
  union of intervals [F, G] = {H : F ⊆ H ⊆ G}, G ∈ Δ, |G| ≥ k ("tops ≥ k"). Write sd(Δ) for the largest such k.
  The statement does not depend on the field.
- Lemma T (proved in ../ALGEBRA-30/result.md for any simplicial complex): sd(Δ) ≥ k iff the faces of size ≤ k can be
  partitioned into intervals whose tops have size exactly k. It applies here because D(n, m) is a simplicial complex.
  Every SAT search below uses it: one candidate interval per k-face.
- Facet bound: if H is a facet (maximal face) of Δ, then the interval that contains H has top H. Hence sd(Δ) ≤ min |facet|.
- Link bound: if lk H = {Z : Z ∩ H = ∅, Z ∪ H ∈ Δ}, then sd(Δ) ≤ |H| + sd(lk H). Proof: intersect each interval with the
  star of H. [F, G] ∩ {X ⊇ H} = [F ∪ H, G] if H ⊆ G, and its link part is [F \ H, G \ H].

## Result 1 (Theorem A): counterexamples for every m ≥ 3

**Theorem A.** Let m ≥ 3 and n = p(m+1) + d with p ≥ 1 and ⌈(m+1)/2⌉ ≤ d ≤ m − 1. Then
sdepth(S/J_{n,m}) = ψ(n, m) = ϕ(n, m) − 1. Hence Conjecture 1.7 is false for all such n ≥ 3(m+1)+1. For each m ≥ 3 this is
⌊(m−1)/2⌋ residue classes mod m + 1, so infinitely many n.

Proof. Let c = ⌊(m−1)/2⌋. Take the cyclic 0/1 word of length n

  w = (1^c 0 1^(m−1−c) 0)^p 1^(d−1) 0,

and let H be its set of 1-positions. Its runs of ones are c, m−1−c (p times each) and d − 1. Each run is ≤ m − 1, and
the runs are separated by single zeros, so H ∈ D(n, m). Every zero lies between two runs whose lengths sum to at least
m − 1:
- c + (m−1−c) = m − 1;
- (m−1−c) + (d−1) ≥ m − 1, because d − 1 ≥ ⌈(m+1)/2⌉ − 1 = ⌈(m−1)/2⌉ ≥ c;
- (d−1) + c ≥ m − 1, because d − 1 ≥ ⌈(m−1)/2⌉ = m − 1 − c.
Adding any zero therefore creates m consecutive ones, so H is a facet. |H| = p(m−1) + d − 1 = ψ(n, m). By the facet bound,
sdepth(S/J_{n,m}) ≤ ψ. The source's Theorem 1.4 gives ≥ ψ. ∎

Smallest counterexamples in the conjectured range n ≥ 3(m+1)+1, at n = 3(m+1)+⌈(m+1)/2⌉:
- m = 3, n = 14: facet 1010…10 (seven ones), ϕ = 8, sdepth = 7.
- m = 4, n = 18: ϕ = 12, sdepth = 11.
- m = 5, n = 21 and n = 22: ϕ = 15, 16.

Remark (minimum facet size). The minimum facet size of D(n, m) is ⌈n(m−1)/(m+1)⌉, checked by brute force for
2 ≤ m ≤ 6 and 2m ≤ n ≤ 20 (sat/minfacet.py). This number is < ϕ(n, m) exactly when 1 ≤ d ≤ m − 1 and
2d ≥ m + 1. So in the remaining residues 1 ≤ d ≤ ⌊m/2⌋ the facet bound gives nothing.

Checks:
- sat/facet_cert.py 80 12 builds w and tests the facet property directly: 234 cases, 0 failures (sat/logs/facet_cert.log).
- SAT (encoding A31, sat/gen.c) is UNSAT for (n, m, k) = (14, 3, 8). The generator reports the face 5461 = {1,3,…,13}
  (and its rotation) as contained in no 8-face. So the UNSAT answer is this facet, and the instance contains the empty
  clause. A DRAT proof would be trivial: the instance contains the empty clause. drat-trim is not installed; the facet
  argument above is the independent certificate. The same encoding is SAT at k = 7 (sat/parts/p_14_3_7.txt, VALID
  under both checkers), as Theorem A predicts.

## Result 2: the path theorem, a gluing lemma, and a recursion n → n + m + 1

**Lemma P_m (path).** For all m ≥ 2 and N ≥ 0, P(N, m) has an interval partition with tops ≥ ϕ(N, m). Source [5]
proves this non-constructively; this is an explicit proof.
- N ≤ m − 1: the single interval [∅, [N]].
- N = m: [{1, …, i−1}, [m] \ {i}] for i = 1, …, m.
- m + 1 ≤ N ≤ 2m, q = N − m − 1 (0 ≤ q ≤ m − 1). Pass to complements. Z = [N] \ X is a transversal of the windows
  w_i = [i, i+m−1], i = 1, …, q + 2. Put C0 = [q+2, m], Left = [1, q+1], Right = [m+1, N].
  (i) If Z meets C0 (every window contains C0), let y = min(Z ∩ C0). All transversals with this y form an interval with
  bottom {y}. (ii) If Z avoids C0, then Z meets Left (w_1 ⊆ Left ∪ C0) and Right (w_{q+2} ⊆ C0 ∪ Right). Put
  x = max(Z ∩ Left) and y + m = min(Z ∩ Right). Then Z is a transversal iff x ≥ y: the window w_i is missed iff
  x < i ≤ y. The transversals with given (x, y) form an interval with bottom {x, y+m}. All bottoms have size ≤ 2, so all
  tops have size ≥ N − 2 = ϕ(N, m).
- N ≥ 2m + 1: induction from N0 = N − m − 1 ≥ m by the path version of Lemma G below, with the new block placed at one
  end. The local factor is P(r + m + 1, m), r ≤ m − 1, which is covered by the previous case. Each interval gains
  ϕ(r+m+1) − r = m − 1, and ϕ(N0) + m − 1 = ϕ(N).

**Lemma G (gluing).** Let m ≥ 2, b ≥ 1, n' ≥ m, n = n' + b. Insert a path A = a_1…a_b between n' and 1 to get C_n.
Let 𝒫 be an interval partition of P(n', m). For [F, G] ∈ 𝒫, let r and u be the lengths of the runs of G ending at n' and
starting at 1 (each ≤ m − 1; they are disjoint since G ≠ [n']), q = r + u, ρ = these runs, and σ = (the r-run, A, the
u-run), a path of q + b vertices of C_n. Let τ(F, G) = sd of B(F, G) = {Y ⊆ σ : Y ⊇ F ∩ ρ, no m consecutive in σ}.
Then D(n, m) has an interval partition with all tops ≥ min over 𝒫 of (|G| − q + τ(F, G)).
Proof. Every face X of C_n has X ∩ [n'] ∈ P(n', m), so X ∩ [n'] lies in exactly one I = [F, G] ∈ 𝒫. Fix I. For X with
X ∩ [n'] ∈ I, an m-run of X either lies in [n'], which is impossible since X ∩ [n'] ⊆ G, or meets A. Its vertices in
[n'] are in G and contiguous with A, so they lie in ρ, and the m-run lies in σ. Hence
{faces X : X ∩ [n'] ∈ I} = [F \ ρ, G \ ρ] × B(F, G). A partition of B(F, G) with tops ≥ τ gives intervals with tops
≥ |G| − q + τ. The blocks for different I are disjoint and cover D(n, m). ∎
Values used. B(F, G) ⊇ B(∅, G) restricted to Y ⊇ F ∩ ρ. Restricting an interval [P, Q] of a partition of B(∅, G) gives
[P ∪ (F ∩ ρ), Q] or nothing ("filter argument"). So τ ≥ sd(P(q + b, m)) ≥ ϕ(q + b, m). For b = m + 1:
- q ≤ m − 1 gives τ − q ≥ m − 1;
- q = m gives τ − q ≥ m − 2;
- q ≥ m + 1 gives τ − q ≥ m − 3.
If q ≥ m and F ⊇ ρ, then B ≅ K(α, β) = {T ⊆ A : {a_1..a_{α+1}} ⊄ T, {a_{m+1−β}..a_{m+1}} ⊄ T} with α = m−1−r and
β = m−1−u. These two windows are disjoint since α + β ≤ m − 2, and K = ∂(window 1) × ∂(window 2) × 2^(middle). So
sd(K) = (α+1−1) + (β+1−1) + (m+1−α−β−2) = m − 1, and τ − q = m − 1.

**Theorem C.** Let m ≥ 2 and n ≥ 2m. Then sdepth(S/J_{n+m+1,m}) ≥ sdepth(S/J_{n,m}) + m − 1. So if
sdepth(S/J_{n,m}) = ϕ(n, m), then sdepth(S/J_{n+j(m+1),m}) = ϕ for all j ≥ 0 (upper bound: source Theorem 1.4).
Proof. Let t = sdepth(S/J_{n,m}) ≤ ϕ(n, m). Then P(n, m) = D(n, m) ⊔ Q, where Q = the path faces with r + u ≥ m. Partition:
- D(n, m) by an optimal partition. Its tops have q ≤ m − 1 and |G| ≥ t, so they get gain m − 1.
- Q by blocks. For each (r, u) with r, u ≥ 1 and r + u = q ≥ m, the block is {1..u} ∪ {n−r+1..n} plus a face of the
  path u+2 … n−r−1 (length n − q − 2 ≥ 0). Use the intervals [ρ ∪ U, ρ ∪ V], [U, V] from Lemma P_m. Here F ⊇ ρ, so the gain
  is m − 1, and |G| ≥ q + ϕ(n − q − 2).
Since ϕ(n) − ϕ(n − q − 2) ≤ (q + 2) − 2 = q (floor and ceiling each rise by at least 1 over a step of q + 2 ≥ m + 2),
every top of Lemma G is ≥ min(t, ϕ(n)) + m − 1 = t + m − 1. ∎
For m = 2 this is ../ALGEBRA-30 Theorem 2 / Remark (a). For residues with sdepth = ψ it gives ψ again, which is consistent.

Computer check of the constructions (sat/construct.py implements Lemma P_m, Lemma G and Theorem C literally):
- sat/pathtest.sh 7 22: the path partitions for 2 ≤ m ≤ 7, 0 ≤ N ≤ 22 are VALID with tops ≥ ϕ(N, m) (138 cases).
- sat/verify_rec.sh (log sat/logs/verify_rec.log): Theorem C iterated from the SAT bases. Every output is VALID under
  check.c (and check2.py for n ≤ 18):
  - m = 3: 9 → 13 → 17 → 21;
  - m = 4: 11 → 16 → 21;
  - m = 5: 13 → 19 → 25 (n = 25: 23 712 intervals, 21 842 481 faces);
  - sdepth = ψ cases: (14, 3) → 18 → 22;
  - d ∈ {0, m} cases: (11, 3) → 15, (10, 4) → 15, (15, 4) → 20.
  - m = 6: 15 → 22, 16 → 23;
  - m = 2 cross-check with ALGEBRA-30: `construct.py step 2 10 ../ALGEBRA-30/p10.txt out 3` gives n = 19, VALID at k = 7;
  - (12, 4) at ψ = 7 → n = 17 with tops ≥ 10 = ψ(17, 4) (sat/rec/c17_from12.txt): 1747 of its 2683 intervals have
    top 10, so the gap at (17, 4) is not local.

## Result 3: base cases by SAT, and what is proved

SAT encoding A31 (sat/gen.c) for "sd(D(n, m)) ≥ k". It uses Lemma T: per k-face G, the bottom bits b[G, v] and the
membership x[G, H] (H ⊆ G), with the chained definition x[G, H] ↔ x[G, H ∪ w] ∧ ¬b[G, w] and x[G, G] = 1. Each face of
size ≤ k is in exactly one interval (ALO clause plus sequential-counter AMO). Symmetry breaking: the top of the interval
containing ∅ is a dihedral orbit representative. Solver: CaDiCaL 2.1.2. Found partitions are checked by sat/check.c
(bitmask array) and sat/check2.py (set-based, faces enumerated by DFS), without the symmetry assumption.

| m | n | d | p | k = ϕ | result | file |
|---|---|---|---|---|---|---|
| 3 | 7 | 3 | 1 | 4 | SAT (d = m, known) | parts/p_7_3_4.txt |
| 3 | 9 | 1 | 2 | 5 | **SAT** | parts/p_9_3_5.txt |
| 3 | 10 | 2 | 2 | 6 | UNSAT (Theorem A) | – |
| 3 | 11 | 3 | 2 | 6 | SAT (known) | parts/p_11_3_6.txt |
| 3 | 13 | 1 | 3 | 7 | SAT | parts/p_13_3_7.txt |
| 3 | 14 | 2 | 3 | 8 | UNSAT (Theorem A); SAT at 7 | parts/p_14_3_7.txt |
| 4 | 10 | 0 | 2 | 6 | SAT (known) | parts/p_10_4_6.txt |
| 4 | 11 | 1 | 2 | 7 | **SAT** | parts/p_11_4_7.txt |
| 4 | 12 | 2 | 2 | 8 | UNSAT (below range; link bound, see below) | – |
| 4 | 15 | 0 | 3 | 9 | SAT (known) | parts/p_15_4_9.txt |
| 4 | 17 | 2 | 3 | 11 | **UNKNOWN** (time limit) | – |
| 5 | 13 | 1 | 2 | 9 | **SAT** | parts/p_13_5_9.txt |
| 5 | 14 | 2 | 2 | 10 | UNSAT (below range; link bound) | – |
| 6 | 15 | 1 | 2 | 11 | **SAT** (3 s) | parts/p_15_6_11.txt |
| 6 | 16 | 2 | 2 | 12 | **SAT** (72 s) | parts/p_16_6_12.txt |
| 6 | 17 | 3 | 2 | 13 | not run (≈ 7 M variables); < ϕ by the link bound (below range) | – |

sat/table.sh also runs k = value + 1. For m = 3 and n = 7…14 the solver is SAT at the claimed value and UNSAT one above:
ϕ for d ∈ {0, 1, 3}, ψ for d = 2. The same holds for (12, 4) at 7/8 and (14, 5) at 9/10. All of this matches source
Theorem 1.4 and Corollary 1.5.

**Corollary (proved cases of Conjecture 1.7).** By Theorem C with the bases in bold, sdepth(S/J_{n,m}) = ϕ(n, m) holds for:
- m = 3, n ≡ 1 (mod 4), n ≥ 9 (base n = 9);
- m = 4, n ≡ 1 (mod 5), n ≥ 11 (base n = 11);
- m = 5, n ≡ 1 (mod 6), n ≥ 13 (base n = 13);
- m = 6, n ≡ 1 (mod 7), n ≥ 15 and n ≡ 2 (mod 7), n ≥ 16 (bases n = 15, 16);
- all m and d ∈ {0, m} (source Corollary 1.5);
- m = 2, all n ≥ 10 with n ≡ 1 (mod 3) (ALGEBRA-30; Theorem C with m = 2 reproves its recursion).

Resulting status of Conjecture 1.7, for n ≥ 3(m+1)+1:
- m = 3: **true iff n ≢ 2 (mod 4)**. This is complete.
- m = 4: true for n ≡ 0, 1, 4 (mod 5); false for n ≡ 3; **open for n ≡ 2** (reduced by Theorem C to the single case n = 17).
- m = 5: true for n ≡ 0, 1, 5 (mod 6); false for n ≡ 3, 4; **open for n ≡ 2** (reduced to n = 20).
- m = 6: true for d ∈ {0, 1, 2, 6}; false for d ∈ {4, 5}; open for d = 3 (n ≡ 3 mod 7, reduced to n = 24; the p = 2 case
  (17, 6) has sdepth < ϕ by the link bound, sat/linkbound.py 17 6 10, but it is below the range).
- m ≥ 7: false for ⌈(m+1)/2⌉ ≤ d ≤ m − 1; true for d ∈ {0, m}; open for 1 ≤ d ≤ ⌊m/2⌋.
  Each open residue d reduces to the single case n = 3(m+1)+d. If sdepth = ϕ there, Theorem C gives every larger n in
  the class. If sdepth < ϕ there, the conjecture fails there.
- No uniform-in-m base case was found. The p = 2 bases (n = 2m + 3, d = 1) are found by SAT for m = 3, 4, 5, 6, and the d = 2 base n = 16 for m = 6. The
  gluing search (Lemma G with exact local values) is UNSAT for the m = 3, 4, 5 ones (blocks b = m + 1 … m + 3 tried for
  m = 4), so it does not give a hand-checkable base either.

## Result 4: the open residue d = 2 (m = 4, 5): what was tried

- p = 2 fails: (12, 4) and (14, 5) are UNSAT. These are below the conjectured range. The link bound explains them:
  - (12, 4): H = {1, 3, 5, 8, 10}, whose link is Ind(C_7) on the seven zeros. sd(Ind C_7) = 2 (ALGEBRA-30), so
    sdepth ≤ 5 + 2 = 7 < 8.
  - (14, 5): H = {1, 3, …, 13}, link Ind(C_7) again, so sdepth ≤ 7 + 2 = 9 < 10.
  - Script: sat/linkbound.py.
- (17, 4), k = 11:
  - Direct SAT: 1292 tops, 5.2 M variables, 15.6 M clauses. No answer within 1400 s (5.7 GB). A second run with the
    `--sat` preset also gave no answer within 1400 s (6.2 GB).
  - Link bound: no obstruction among faces whose link has ≤ 15 vertices, which is every face of size ≥ 2
    (sat/linkbound.py 17 4 15, sat/logs/linkbound_17_4_15.log).
  - Hilbert depth ≥ ϕ (hd.py, from the release entry).
  - Gluing searches (Lemma G with the exact local values τ from sat/tau.py; sat/genglue.c) are UNSAT for blocks
    b = 5, 6, 7, 8, 9 (n' = 12 … 8; tables sat/tau_4*.txt). That means no partition of the "product" shape exists. It does not mean sdepth < ϕ.
- (20, 5), k = 14: direct SAT is too large (82 M membership variables). The gluing search with b = 6 is UNSAT. Link
  bound: no obstruction among faces whose link has ≤ 10 vertices.
- Reflection-invariant partitions (sat/gensym.c, cross-checked by adding symmetry clauses to gen.c): none exist even
  where partitions do exist (n = 5, 7, 9, 11, 13). The fixed faces are presumably the obstruction; this was not analysed.
  The symmetry reduction is useless here.

**GAP:** (17, 4), (20, 5) and (24, 6) undecided; all 1 ≤ d ≤ ⌊m/2⌋ undecided for m ≥ 7
(SAT size grows as 2^(2m−1) per top).

## Replay

`bash ./sat/replay.sh`
(about 2 minutes; log sat/logs/replay.log, 57 VALID lines, no INVALID). It compiles the C tools and runs:
- the facet certificates;
- the small SAT table;
- both checkers on the stored partitions;
- the path tests;
- the Theorem C chain;
- the gluing demos;
- the link-bound examples.
The direct (17, 4) search is not replayed (run `CADOPT="-t 1400" sat/run.sh 17 4 11 1`).

## Handoff

- Goal: decide Conjecture 1.7, sdepth(S/J_{n,m}) = ϕ(n, m) for n ≥ 3(m+1)+1.
- Assumptions:
  - the floor/ceiling reading of ϕ and ψ (forced by the source's pd formulas);
  - the HVZ partition characterization;
  - source Theorem 1.4 (lower bound ψ, upper bound ϕ);
  - source Corollary 1.5 (d ∈ {0, m}).
  Lemma P_m is proved here; [5] is not needed.
- Result:
  - false for all m ≥ 3 in the residues ⌈(m+1)/2⌉ ≤ d ≤ m − 1, with sdepth = ψ there (Theorem A);
  - Theorem C: sdepth(n + m + 1) ≥ sdepth(n) + m − 1 for n ≥ 2m;
  - true for d = 1 when m = 3, 4, 5, 6, and for d = 2 when m = 6;
  - complete answer for m = 3;
  - open: d = 2 for m = 4, 5 (single cases n = 17, 20), d = 3 for m = 6 (n = 24), and 1 ≤ d ≤ ⌊m/2⌋ for m ≥ 7.
- Failed attempts:
  - gluing (Lemma G) bases for p = 2 and for (17, 4), (20, 5);
  - reflection-invariant search;
  - direct SAT (17, 4) within 25 min.
- Evidence: sat/parts/*.txt (SAT bases p_*, path partitions g_*), sat/rec/*.txt, sat/logs/*.log, sat/tau_*.txt (local
  tables with partitions).
- Replay command: see Replay.
- Next test:
  - decide (17, 4) with k = 11, for example by cube-and-conquer on the orbit of the top of [∅, G0] (≈ 40 cubes,
    each ≤ 25 min) or on a larger machine. If SAT, Theorem C proves m = 4 completely. If UNSAT, check the result with
    an LRAT/DRAT checker; then the conjecture also fails at d = 2 = m/2;
  - then (20, 5) by a smaller encoding;
  - the release README (../../release/ALGEBRA-31/README.md) still says OPEN and should be changed to "disproved" after
    review.


## Corrections after a second check

* The remark that ψ is the minimum facet size is only checked by computer; the direction used
  (sdepth ≤ size of any facet) has a short proof in a separate check (not included)
* "Smallest counterexample" is correct for m = 3 ((n, m) = (14, 3)). For m = 4 and m = 5 the stated
  cases are only the smallest given by Theorem A, since n = 17 (m = 4) and n = 20 (m = 5) are undecided.
* "Reduced to a single case" holds in one direction only: deciding that case decides the residue
  class only if the answer there is positive (through Theorem C).
* The reading of the source's Corollary 1.5 is a reconstruction of a garbled text layer; the only
  reading consistent with the source's depth formula is d ∈ {0, m}, and it does not conflict with
  Theorem A.
