# ALGEBRA-30: Cimpoeaş, Conjecture 1.12 (arXiv:1411.0624)

**Status: PROVED** (hand proof below, checked by computer up to n = 31; not peer reviewed).md: every point upheld, no gap).

## Statement

K a field, S = K[x_1, …, x_n], J_n = (x_1x_2, …, x_{n−1}x_n, x_nx_1) the edge ideal of the n-cycle C_n.

Conjecture 1.12: for **all** n ≥ 10 with n ≡ 1 (mod 3), sdepth(S/J_n) = ⌈n/3⌉ = (n+2)/3.

Known in the source (Theorem 1.9, Proposition 1.8): ⌈(n−1)/3⌉ ≤ sdepth(S/J_n) ≤ ⌈n/3⌉ for n ≡ 1 (mod 3), n ≥ 7, so only the
lower bound sdepth(S/J_n) ≥ (n+2)/3 is open. The source reports n = 10, 13 (computer, CoCoA).

## Definitions used

- Δ_n = Ind(C_n): the independent sets of C_n (= faces of the Stanley–Reisner complex of J_n), ordered by inclusion.
  For a path on vertices v_1–…–v_L, Ind(path) likewise.
- Herzog–Vladoiu–Zheng (source, ref. [10]): sdepth(S/J_n) ≥ k iff Δ_n is a disjoint union of intervals
  [F, G] = {H : F ⊆ H ⊆ G} with G ∈ Δ_n and |G| ≥ k ("tops ≥ k"). This is field independent.
- Lemma T (truncation, = source Cor. 2.3; proved here directly): Δ_n has a partition with tops ≥ k iff the faces of size ≤ k
  have a partition into intervals [F, G] with |G| = k exactly.
  Proof. (⇐) add the singletons [H, H] for |H| > k. (⇒) for an interval [F, G], |F| ≤ k ≤ |G|, the sets of size ≤ k in it
  are F ∪ (subsets of size ≤ j of an m-set), j = k − |F| ≤ m = |G \ F|. The subsets of size ≤ j of [m] split into intervals
  with tops of size exactly j, by induction on m: those avoiding m (induction, tops j, if j ≤ m − 1) and m ∪ (subsets of size
  ≤ j − 1 of [m − 1]) (induction, tops j − 1, plus m); if j = m it is one interval; j = 0 gives {∅}. Intervals with |F| > k
  meet sizes ≤ k in nothing. ∎
  Consequence for search: one variable per (F, G), |G| = k, F ⊆ G, and every k-face G is the top of exactly one interval.

## Result 1: n = 16 and n = 19 decided

sdepth(S/J_16) = 6 and sdepth(S/J_19) = 7: explicit partitions found by SAT, verified by two independent checkers.

- Encoding A (sat/gen_a.py): one-hot f[G,F] per k-set G; c[G,H] ⇔ ∨_{F⊆H} f[G,F]; each face H, |H| ≤ k: exactly one G ⊇ H
  with c[G,H] (Lemma T). Symmetry breaking (D_n acts on partitions; the interval containing ∅ is [∅, G_0]; apply a symmetry
  taking G_0 to the least element of its orbit): one clause "f[G,∅] for some orbit representative G". This only restricts the
  search; the found partitions are checked without it.
- Solver: CaDiCaL 2.1.2 (the binary shipped in the local Lean toolchain). n = 16: 81 495 vars, 387 086 clauses, SAT in 0.07 s.
  n = 19: 624 168 vars, 3.8 M clauses, SAT in 0.68 s, about 0.5 GB.
- Partitions (one interval "F G" per line, bitmasks, bit i−1 = vertex i, truncated form, tops exactly k):
  sat/part16.txt (336 intervals), sat/part19.txt (1254 intervals).
- Checkers: sat/check.c (bitmask array over all 2^n subsets) and sat/check2.py (set-based recursion over independent sets).
  Both: VALID; n = 16 has 2207 faces, n = 19 has 9349. Both reject a deleted line and a duplicated line.
- Sanity of the encoding against the source: n = 7, k = 3 UNSAT (source Example 2.5); n = 8, 9, 11, 12 SAT at ⌈(n−1)/3⌉ and
  UNSAT one above (source Theorem 1.9(1)); n = 10, 13 SAT at 4, 5 and UNSAT at 5, 6 (sat/sanity.log).
  Encoding B (sat/gen_b.py, row variables, tops of size k or k+1) also gives SAT for n = 10, 13, 16.

The earlier randomized DFS (sd3.c) that failed at n = 16 was a weak search, not an obstruction.

## Result 2: recursion C_n → C_{n+3} (proves the conjecture)

**Lemma P** (Ştefan, source Lemma 1.6; constructive proof here). Ind(path on L vertices) has a partition with tops ≥ ⌈L/3⌉.
Proof. L = 0: {∅}. L = 1: [∅, {v_1}]. L = 2: [∅, {v_1}], [{v_2}, {v_2}]. L = 3: [∅, {v_1, v_3}], [{v_2}, {v_2}].
L ≥ 4: write the path v_1–…–v_j–a–b–c (j = L − 3 ≥ 1), T = S ∩ {a, b, c} ∈ {∅, {a}, {b}, {c}, {a,c}}, S′ = S \ T.
T ∈ {∅, {c}}: S′ ∈ Ind(P_j); cover by [F, G ∪ c] for [F, G] in a partition of Ind(P_j). T = {b}: [F ∪ b, G ∪ b].
T ∈ {{a}, {a,c}}: v_j ∉ S′, S′ ∈ Ind(P_{j−1}); cover by [U ∪ a, V ∪ {a, c}] for [U, V] in a partition of Ind(P_{j−1}).
Tops ≥ min(⌈j/3⌉ + 1, ⌈(j−1)/3⌉ + 2) = ⌈L/3⌉. ∎

**Theorem 2.** Let n ≥ 4 and let 𝒫 be a partition of Δ_n into intervals with all tops ≥ m. Then Δ_{n+3} has a partition into
intervals with all tops ≥ min(m + 1, ⌈(n+5)/3⌉). Hence sdepth(S_{n+3}/J_{n+3}) ≥ min(sdepth(S_n/J_n) + 1, ⌈(n+5)/3⌉).

Proof. Label C_{n+3} as 1, …, n, a, b, c (a = n+1, b = n+2, c = n+3), cycle order 1–2–…–n–a–b–c–1. For a face S put
T = S ∩ {a, b, c} ∈ {∅, {a}, {b}, {c}, {a,c}} and S′ = S ∩ [n]. Then S is a face iff S′ is independent in the path 1–…–n and:
T = ∅ or {b}: no further condition; T = {a}: n ∉ S′; T = {c}: 1 ∉ S′; T = {a,c}: 1, n ∉ S′.
Ind(path 1–…–n) = Δ_n ⊔ Q, Q = {S′ : 1, n ∈ S′} = {1, n} ⊔ Ind(path 3–…–(n−2)). Faces with T ∈ {{a}, {c}, {a,c}} have
S′ ∈ Δ_n. So the faces of C_{n+3} are the disjoint "blocks" (T, I) = {T ∪ S′ : S′ ∈ I, S′ allowed for T} for I ∈ 𝒫, plus
the blocks (T, Q) for T ∈ {∅, {b}}. The restriction of I = [F, G] to "x ∉ S′" is [F, G \ x] if x ∉ F, empty if x ∈ F.
Since G ∈ Δ_n, G contains at most one of 1, n. New intervals:

1. Every I = [F, G]: [F ∪ b, G ∪ b] covers (b, I). Top ≥ m + 1.
2. I with |G| = m and n ∉ G ("lift by a"): [F, G ∪ a] covers (∅, I) and (a, I). Then:
   - 1 ∉ G: [F ∪ c, G ∪ c] covers (c, I) and [F ∪ {a,c}, G ∪ {a,c}] covers (ac, I). Tops m + 1, m + 2.
   - 1 ∈ G \ F: Y_I = [F ∪ c, (G \ 1) ∪ {a, c}] covers (c, I) ∪ (ac, I). Top m + 1. It is a face since n ∉ G.
   - 1 ∈ F: (c, I) and (ac, I) are empty.
3. I with |G| = m and n ∈ G (so 1 ∉ G; "lift by c"): [F, G ∪ c] covers (∅, I) and (c, I). Then:
   - n ∈ G \ F: Y_I = [F ∪ a, (G \ n) ∪ {a, c}] covers (a, I) ∪ (ac, I). Top m + 1. Face since 1 ∉ G.
   - n ∈ F: (a, I) and (ac, I) are empty.
4. I with |G| ≥ m + 1: [F, G] covers (∅, I); if n ∉ F, [F ∪ a, (G \ n) ∪ a] covers (a, I); if 1 ∉ F,
   [F ∪ c, (G \ 1) ∪ c] covers (c, I); if 1, n ∉ F, [F ∪ {a,c}, (G \ {1,n}) ∪ {a,c}] covers (ac, I).
   Tops ≥ |G| ≥ m + 1 (at most one of 1, n is removed).
5. (∅, Q) ∪ (b, Q): for [U, V] in a partition of Ind(path 3–…–(n−2)) with tops ≥ ⌈(n−4)/3⌉ (Lemma P),
   [U ∪ {1, n}, V ∪ {1, n, b}]. Top ≥ ⌈(n−4)/3⌉ + 3 = ⌈(n+5)/3⌉. (1, n, b pairwise non-adjacent in C_{n+3}.)

Each top is independent in C_{n+3} (a needs n, b ∉; c needs 1, b ∉; b needs a, c ∉; checked case by case above). Each block
(T, I) and (T, Q) is covered by exactly one of the listed intervals, and each listed interval is exactly the union of the
blocks named; so the list is a partition of Δ_{n+3}. ∎

**Corollary (Conjecture 1.12).** For all n ≥ 10 with n ≡ 1 (mod 3), sdepth(S/J_n) = ⌈n/3⌉ = (n+2)/3.
Proof. Induction on n. n = 10: the partition ../p10.txt (27 intervals, tops ≥ 4) is VALID under both checkers (also the
source's CoCoA value). Step: if sdepth(S/J_n) ≥ (n+2)/3, Theorem 2 gives sdepth(S/J_{n+3}) ≥ min((n+5)/3, ⌈(n+5)/3⌉)
= (n+5)/3. Upper bound: source Theorem 1.9(2). ∎

Remarks. (a) Theorem 2 with source Theorem 1.9 gives sdepth(S/J_{n+3}) ≥ sdepth(S/J_n) + 1 for every n ≥ 4, since
sdepth(S/J_n) ≤ ⌈n/3⌉ < ⌈(n+5)/3⌉. (b) For n ≡ 1 the chain must start at n = 10, not 7: sdepth(S/J_7) = 2 < 3.

Computer check of Theorem 2 (sat/construct.py implements exactly items 1–5 and Lemma P): starting from p10, the produced
partitions for n = 13, 16, 19, 22, 25, 28, 31 are VALID with tops ≥ (n+2)/3 (check.c; check2.py too for n ≤ 22; n = 31:
119 593 intervals, 3 010 349 faces = Lucas number L_31, no singletons needed). From SAT bases at n = 4…9 and from part16,
part19 it reproduces the known values ⌈(n−1)/3⌉ for n ≡ 0, 2 up to n = 25 (sat/sanity_rec.log). Small stored outputs:
sat/rec/c13.txt … c22.txt; larger n are regenerated in seconds.

**GAP:** none in the argument. It relies on the Herzog–Vladoiu–Zheng partition characterization and on source Theorem 1.9(2)
for the upper bound (both published). The proof has not been formalized and is not peer reviewed.

## Failed attempt

First recursion design needed hypothesis H(v): a partition of Δ_n with tops ≥ m in which every interval with |G| = m avoids
a vertex v. SAT (encoding B, sat/hv.sh, sat/hv.log): H(v) is false for n = 10, 13, 16. The final construction avoids it by
lifting each minimal-top interval by a or by c, whichever is free, and absorbing the leftover with {a, c}.

## Replay

`bash ./sat/replay.sh` (about 8 s,
peak about 2.2 GB in the n = 31 check; log in sat/replay.log, 60 VALID lines, no INVALID).

## Handoff

- Goal: decide Conjecture 1.12 (sdepth(S/J_n) = ⌈n/3⌉, n ≡ 1 mod 3, n ≥ 10).
- Assumptions: HVZ characterization; source Theorem 1.9(2) upper bound; reading of the lost brackets as ⌈ ⌉ (matches the
  source's values 4, 5 at n = 10, 13).
- Result: proved for all such n (Theorem 2 + base n = 10); n = 16, 19 also solved directly by SAT.
- Failed attempts: randomized DFS (sd3.c) at n = 16; hypothesis H(v) (false for n = 10, 13, 16).
- Evidence: sat/part16.txt, sat/part19.txt, sat/sat_16.log, sat/sat_19.log, sat/replay.log, sat/sanity*.log, sat/hv.log.
- Replay command: see Replay.
- Next test: independent reading of the proof of Theorem 2; optionally a Lean formalization of the block bookkeeping;
  the same lifting idea for Cimpoeaş's path-ideal generalization (arXiv:1601.00261, Conjecture 1.7). The release README
  (../../release/ALGEBRA-30/README.md) still says OPEN and should be updated after review.
