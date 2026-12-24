# WAVE2_IMAR-14: Ichim–Katthän–Moyano-Fernández, Conjecture 6.2 (1) and (3) (arXiv:1405.3602)

**Status: part (3) DISPROVED** (explicit counterexample in 10 variables; hand proofs plus one replayable computer
certificate; not peer reviewed; the counterexample to (3) was.md: upheld)). **Part (1): OPEN** (no counterexample found; partial results proved).

Counterexample to (3). In S = K[x_1, …, x_10] let

  I = (x_1x_2, x_1x_3, x_2x_3) · (x_4x_5, x_4x_6, x_5x_6) · (x_7x_8x_9, x_7x_8x_10, x_7x_9x_10, x_8x_9x_10)

(36 squarefree generators of degree 7). Then **sdepth(I) = 7 = sdepth(S/I)**, so for L = L_I
spdim_I L = 3 = spdim_Q L, and (3) "spdim_I L ≤ spdim_Q L − 1" fails. Here depth(S/I) = 6, so Stanley's inequality holds
for I and for S/I, and (1) holds for this L with equality. L ≅ {0̂} ⊕ (A_3 × A_3 × A_4), A_k = k pairwise
incomparable atoms below one top element (81 elements, 36 atoms). The same happens for the block sizes (2,4,5), (3,3,5)
(11 variables), (2,5,5), (2,4,6) (12 variables), and for a perturbed non-product complex (section 3).

## 1. Statement and definitions (copied from the source, local text papers/1405.3602.txt)

Definition 2.3. The Stanley projective dimension spdim_S M of M is the minimal projective dimension of a Stanley
decomposition of M. "Note that spdim_S M = n − sdepth_S M by the Auslander–Buchsbaum formula."
Stanley's inequality is equivalent to pdim M ≥ spdim M (⋆).

Definition 6.1. Let L be an finite atomistic lattice. Choose an ideal I ⊂ S = K[X_1, …, X_n] such that L_I ≅ L. We define
(1) pdim_I L := pdim I, (2) pdim_Q L := pdim S/I, (3) spdim_I L := spdim I and (4) spdim_Q L := spdim S/I.
"Here, the subscripts Q and I stand for 'quotient' and 'ideal'. … Note that it trivially holds that
pdim_I L = pdim_Q L − 1 and that these invariants may depend on the underlying field K. On the other hand, spdim_I L and
spdim_Q L clearly do not depend on the field."

Conjecture 6.2. For all finite atomistic lattices L, it holds that (1) spdim_I L ≤ pdim_I L, (2) spdim_Q L ≤ pdim_Q L,
and (3) spdim_I L ≤ spdim_Q L − 1.
Source after it: DGKM16 "also disproves part (2) of this conjecture. Parts (1) and (3) are still open."
The source introduces 6.2 with "[Ape03a, Conjecture 2], [Ape03b, Conjecture 1] and [Her13, Conjecture 64] can be
formulated for lattices". Remark 6.3: (1) depends on K; the characteristic 0 case implies it for all fields.

Source results used: Theorem 4.5 / Corollary 4.10 (spdim and pdim of I and S/I depend only on the lcm-lattice, so
Definition 6.1 is well defined; invariance under polarization), Proposition 5.2 (bounds via the number of generators;
used only for sanity tests), Remark 5.15.

Translation. For 0 ≠ I ≠ S with L_I ≅ L: spdim = n − sdepth, pdim = n − depth, depth I = depth S/I + 1, so
- (1) ⟺ sdepth(I) ≥ depth(S/I) + 1;   (3) ⟺ sdepth(I) ≥ sdepth(S/I) + 1.
Squarefree setting: I = I_Δ (Δ a simplicial complex on [n]); U = squarefree monomials of I = non-faces. By
Herzog–Vladoiu–Zheng (g = (1,…,1)): sdepth(S/I_Δ) = max over interval partitions of Δ of the least top size, and
sdepth(I_Δ) = the same for U. Subsets of [n] = squarefree monomials (bit i ↔ x_{i+1}).

## 2. Proved lemmas (not peer reviewed)

**Lemma T (truncation).** For a convex P ⊆ 2^[n]: P has an interval partition with all tops |G| ≥ k iff
P_{≤k} has a partition into intervals of P with all tops of size exactly k. (Proof as in ALGEBRA-30.) ∎

**Lemma D (Alexander duality of partitions).** For Γ = Δ^∨ = {[n] \ T : T ∉ Δ} and b(P) := min over interval
partitions of P of the largest bottom size: spdim(I_Δ) = b(Γ) and spdim(S/I_Δ) = b(2^[n] \ Γ).
Proof: T ↦ [n] \ T maps U onto Γ and Δ onto 2^[n] \ Γ, intervals to intervals, top size |G| to bottom size n − |G|. ∎
So (3) ⟺ b(Γ) + 1 ≤ b(2^[n] \ Γ); with Terai's formula pdim(I_Δ) = reg K[Δ^∨] (**cited, not proved here**),
(1) ⟺ b(Γ) ≤ reg K[Γ] for every complex Γ.

**Lemma E (Euler bound).** If a finite family P of sets has an interval partition 𝒫, then
Σ_{x∈P} (−1)^{|x|} = Σ_{[F,F] ∈ 𝒫} (−1)^{|F|}. Hence if all tops have size ≥ k, Σ_P (−1)^{|x|} lies between
−#{x ∈ P : |x| ≥ k odd} and #{x ∈ P : |x| ≥ k even}; the same with bottoms ≤ β and |x| ≤ β.
Proof: in [F, G] with F ≠ G fix v ∈ G \ F; x ↦ x △ {v} pairs the elements with opposite signs. ∎

**Lemma R (restriction).** A partition of P restricts to one of P ∩ 2^W (intervals [F, G ∩ W], F ⊆ W) with the same
bottoms. ∎

**Lemma V (generator of degree 1).** If I = (x_n) + I″S (I″ ⊂ K[x_1..x_{n−1}] squarefree) then
sdepth(S/I) = sdepth(S″/I″) and sdepth(I) ≥ min(sdepth I″, sdepth S″/I″) + 1. (Intervals [F, G ∪ n] for a partition of
U″ and [F ∪ n, G ∪ n] for a partition of Δ″.) ∎

**Proposition P (generators of degree ≥ n − 2).** If n ≥ 3 and every minimal generator of the squarefree ideal
0 ≠ I ≠ S has degree ≥ n − 2, then sdepth(I) ≥ sdepth(S/I) + 1 (and, with Terai's formula, (1) holds).
Proof: Γ = Δ^∨ is a graph (dim ≤ 1); by Lemma D we need b(Γ) + 1 ≤ b(Û), Û = 2^[n] \ Γ; minimal elements of Û are
bottoms of every partition. If Γ has a cycle: b(Γ) ≤ 2; a shortest cycle is a triangle (a minimal non-face of size 3,
so b(Û) ≥ 3) or an induced C_m, m ≥ 4, on W, where Û ∩ 2^W has no element of size < 2 and
Σ_{Û∩2^W} (−1)^{|x|} = χ̃(C_m) = −1 < 0, impossible with bottoms of size 2 (Lemmas R, E). If Γ is a forest: b(Γ) ≤ 1
(root the trees; [∅, e_0], [w, {w, parent(w)}], singletons for the other roots), and b(Û) ≥ 2 unless all minimal
non-faces are vertices, in which case Γ is a simplex with b(Γ) = 0. For (1): reg K[Γ] = 2 if Γ has a cycle, ≥ 1 if two
vertices are non-adjacent, and Γ is a simplex otherwise. ∎ (Sanity: all 41 650 cases with n ≤ 6, logs/graphdual6.log.)

**Lemma G (gluing).** X pure, A ⊊ X induced. If X \ A has no interval partition with tops facets (resp. with bottoms
≤ r), then neither has the complex of k > |A| copies of X glued along A. (Copies meet exactly in A; at most |A|
intervals have their bottom in A, so some copy contains none of them and its part X \ A is partitioned by itself.) ∎

## 3. The counterexample to (3) (Theorem 1)

**Theorem 1.** Let a_1, a_2, a_3 ≥ 2, n = a_1 + a_2 + a_3, blocks B_1, B_2, B_3 of [n] of sizes a_j, and
I = I_1 I_2 I_3 ⊂ K[x_1..x_n], I_j the squarefree Veronese ideal of degree a_j − 1 in the variables of B_j.
Put N = ∏ (a_j − 1) and M = Σ C(a_j, 2).
(a) sdepth(I) ≥ n − 3, with equality if N > n.
(b) sdepth(S/I) ≤ n − 3 if N ≥ M;  (b′) sdepth(S/I) ≤ n − 4 if N > M (then (3) holds for L_I when N > n).
(c) If N > n and sdepth(S/I) ≥ n − 3, then sdepth(I) ≤ sdepth(S/I) and Conjecture 6.2(3) fails for L_I.
Proof. U = {T : |T ∩ B_j| ≥ a_j − 1 for all j} = U_1 × U_2 × U_3, where U_j consists of the a_j sets of size a_j − 1 and
B_j itself; so Σ_{T∈U} (−1)^{|T|} = ∏_j (−1)^{a_j} (1 − a_j) = (−1)^{n+1} N.
(a) Every T ∈ U has |T| ≥ n − 3, so singletons give sdepth ≥ n − 3. Suppose U has a partition with tops ≥ n − 2. By
Lemma E, (−1)^{n+1} N = #(singletons of size n − 1) − #(singletons of size n − 2 or n), so N ≤ #{T ∈ U : |T| = n − 1}
= n (all complements of single vertices lie in U). Contradiction if N > n.
(b) Δ = 2^[n] \ U, Σ_Δ (−1)^{|T|} = (−1)^n N. A face of size ≥ n − 2 has size exactly n − 2 and is the complement of a
pair inside one block (M of them). With tops ≥ n − 2 every interval has one of these M tops, so there are ≤ M intervals;
Lemma E gives N = #singletons ≤ M, and N = M would make every interval a singleton, covering only M < |Δ| faces.
(b′) With tops ≥ n − 3 the singletons have size n − 2 (sign (−1)^n, at most M of them) or n − 3 (sign −(−1)^n), so
Lemma E gives N = #(size n − 2) − #(size n − 3) ≤ M. ∎
(c) is immediate from (a) and the translation of (3). ∎

Instances (computer step = one interval partition of Δ with tops ≥ n − 3, found by SAT, written to cert/, re-checked by
the stand-alone checker check_part.py, which rebuilds I from its generators):

| blocks | n | N | M | sdepth I | sdepth S/I | certificate |
|---|---|---|---|---|---|---|
| (3,3,4) | 10 | 12 | 12 | 7 | 7 | cert/j334_Q7.txt (96 intervals, 944 faces) |
| (2,4,5) | 11 | 12 | 17 | 8 | 8 (k = 9 UNSAT, sdm) | cert/j245_Q8.txt (142 intervals) |
| (3,3,5) | 11 | 16 | 16 | 8 | 8 | cert/j335_Q8.txt (136 intervals) |
| (2,5,5) | 12 | 16 | 21 | 9 | ≥ 9 | cert/j255_Q9.txt (191 intervals) |
| (2,4,6) | 12 | 15 | 22 | 9 | ≥ 9 | cert/j246_Q9.txt (194 intervals) |

(3,3,6) (n = 12, N = 20, M = 21): SAT search stopped at the 1400 s limit, undecided (logs/family.log).

A non-product example: the near-join search at n = 10 (nearjoin.py, 37 hits with sdepth I = sdepth S/I = 7, none for
(1)) also returns complexes that are not Alexander duals of joins, e.g. logs/nj10_example.in (Γ = P_3 * P_3 * P_4 plus
one edge inside a block; I has 36 generators of degree 7 and one of degree 8): verify.py gives a checked partition of
the faces with tops ≥ 7 (cert/nj10_Q7.txt) and UNSAT for sdepth I ≥ 8 (logs/nj10_verify.log).

For (3,3,4) every step was also checked a second way: sdm (encoding A, dancing links + CaDiCaL) gives sdepth S/I = 7,
sdepth I = 7; verify.py (encoding B) gives Q: k = 7 partition found and checked, k = 8 UNSAT; I: k = 7 found, k = 8
UNSAT (logs/j334_verify.log). depth S/I = 6 from Singular 4.4.1 (char 0) and from Hochster's formula in sdm
(logs/singdepth.log); also, by Terai and the Künneth formula, reg K[Γ] = 3, so pdim S/I = 4.
Not shown: whether the family is infinite (**GAP**: a general construction of the partition in (c); the (2, a, a)
family satisfies N > n and N ≤ M for all a ≥ 5); whether a counterexample exists with n ≤ 9 (**GAP**: the searches of
section 4 are not exhaustive). Literature status of this counterexample after 2017 was not checked (no lookups allowed).

Remark (how it was found). The profile system (profile_lp.py: interval counts graded by block sizes, an integer
program solved by HiGHS) is a necessary condition; profile_scan.py lists the block triples where it does not exclude a
failure of (3); (3,3,4) is the smallest. The K_{4,4,4} analogue (4,4,4), n = 12, is tight instead: sdepth I = 9,
sdepth S/I = 8 = depth S/I (Theorem 1(a), (b′) with N = 27 > M = 18 and n = 12; sdepth S/I ≥ 8 and sdepth I ≥ 9 by
checked partitions, logs/k444.log; depth 8 from sdm and from Terai: pdim S/I = reg K[Γ] + 1 = 4).

## 4. Method and search ranges (no violation of (1) anywhere; (3) only in the family above)

- sdm.c / sdl.h (C): sdepth(S/I_Δ) exactly (largest k ≤ min facet size with a partition); for I only the needed test
  sdepth(I) ≥ max(sdepth S/I, depth S/I) + 1, exact value on failure. Decision: counting test, then exact cover
  (dancing links, 10^5 nodes), then CaDiCaL 2.1.2 (encoding A, pipe, time limit 60 s, 10 s in the climb; time-outs are
  counted as "unknown" and listed). depth: Hochster's formula, ranks mod 2147483629 (can only under-estimate the
  char-0 depth); agrees with Singular on 373 + 1 complexes (logs/singdepth.log).
- Sanity (tests.in): sdepth m_n = ⌈n/2⌉ (n ≤ 9); cycles C_3..C_10: sdepth and depth of S/I as in ALGEBRA-30; sdepth of
  I_{n,2} = 2 + ⌊(n−2)/3⌋ (n ≤ 10); complete intersection (x_1x_2, x_3x_4): 2 and 3.
- Ranges, n = 8 (logs/rand8.log, run2.log): 200 000 each of random facets, random pure shellable, random flag, skeleton
  plus faces, random generators, mixtures with Alexander duals; 100 000 each of "two-level" (all sets of size < s
  faces) and Alexander duals of random complexes of dimension ≤ 2, ≤ 3, mixed; tight-region walk 20 000 steps
  (11 686 tight cases sdepth I = max + 1, logs/climb8.log); near-join perturbations 20 000 (logs/nearjoin8.log);
  all 2 362 Z_8-invariant complexes. n = 9: 20 000 per generator (11 generators), all 97 828 Z_9-invariant complexes,
  near-join perturbations 15 000 (logs/nearjoin9.log). Structured families n ≤ 12 with Alexander duals (616: cyclic polytopes, matroids, cross-polytope
  skeleta, surfaces, joins of skeleta, logs/families_named.txt); 5 of them (n = 11) undecided by the time limit
  (logs/unknown11.in). Hall-type two-level class (591, n = 7..10).
- Results: no violation of (1) anywhere. No violation of (3) for n = 8 or 9 (about 1.6 million complexes at n = 8,
  about 330 000 at n = 9, see the logs). SAT time-outs: 10 complexes at n = 9 and 5 family members at n = 11 were first
  undecided; all were re-run with the Euler filter (Lemma E, R) and a 600-1200 s SAT limit and decided, with no
  violation (logs/unknown9.log, logs/unknown11.log). Violations of (3) occur only from n = 10 on, in and near the
  family of Theorem 1 (logs/nearjoin10.log: 37 hits among the first part of 3 000 samples; run stopped at the time
  limit).
- The final binary adds the Euler filter (sound by Lemmas E and R); it changes running time only. rand8.log and
  run2.log were produced before it was added.

## 5. Part (1) and part (c) (DGKM)

- No counterexample to (1) in any range above; in Theorem 1's family (1) holds with equality (depth S/I = n − 4 by
  Terai, sdepth I = n − 3). Proposition E1 (proved): Lemmas E and R can never certify b(Γ) > reg K[Γ], i.e. never
  disprove (1). Proof: for every W, Σ_{x∈Γ_W} (−1)^{|x|} = Σ_q (−1)^{q+1} dim H̃_q(Γ_W), and H̃_q(Γ_W) ≠ 0 forces
  q + 1 ≤ reg K[Γ] (Hochster); dim H̃_q ≤ #faces of size q + 1, so the sum lies between −#{odd faces of size ≤ reg} and
  #{even faces of size ≤ reg}, which is exactly the bound of Lemma E at β = reg. ∎ (1) remains **OPEN**.
- The DGKM complex C is not described in the local source and was not reconstructed (**GAP**). Reformulations for it:
  (1) for I_C ⟺ non-faces of size ≤ d + 1 split into intervals with tops of size d + 1 (d = dim C + 1);
  (1) for I_{C^∨} ⟺ C has a partition (tops free) with bottoms ≤ deg h(C) (Lemma D, Terai). glue.c searched pairs
  (X shellable or flipped 3-ball, A induced 2-ball) for a non-partitionable or bottom-obstructed X \ A: 841 720 +
  751 857 induced pairs, none (logs/glue.log, logs/glue_flips.log). Non-induced A give non-partitionable X \ A (e.g.
  X = {0123, 0124, 0134, 0245, 0345, 1345, 1456, 1357, 1567}, A = {123, 124, 035, 135, 157}) but Lemma G needs A induced.
- J = I + (y) does not transfer (2)-failures: sdepth J ≥ sdepth I (one interval [y, [n] ∪ y]).

## 6. Handoff

- Goal: settle Conjecture 6.2 (1) and (3).
- Assumptions: HVZ description of sdepth of squarefree modules; Hochster's formula; source Theorem 4.5 (lattice
  invariance); Terai's formula only where marked.
- Result: (3) is false: I = I_{3,2}·I_{3,2}·I_{4,3} in 10 disjoint variables (and four more block triples) has
  sdepth I = sdepth S/I (Theorem 1; hand proofs of all bounds except one SAT-found, independently checked partition).
  (1) open; proved: Lemmas T, D, E, R, V, G, Proposition P.
- Failed attempts: counting obstruction alone; Hall-type two-level constructions; random and climbing searches for
  n = 8, 9 (no failure of (3) or (1)); DGKM reconstruction (no facet list); gluing search (no induced pair).
- Evidence: cert/*.txt, logs/j334_verify.log, logs/family.log, logs/singdepth.log, logs/rand8.log, logs/climb8.log,
  logs/run2.log, logs/profile_scan3.txt, logs/glue*.log.
- Replay (counterexample, < 1 min):
  `python -I check_part.py "$(cat cert/j334_ideal.txt)" Q 7 cert/j334_Q7.txt` and `sh family.sh`;
  full: `cc -O2 -o sdm sdm.c -lm && cc -O2 -o circ circ.c && cc -O2 -o glue glue.c && sh run_rand8.sh && sh run2.sh`.
- Next test: (i) a construction proving (c) for all (2, a, a), a ≥ 5, or for (3, 3, a); (ii) exhaustive n = 8, 9 search
  near joins for a smaller counterexample; (iii) for (1): the DGKM complex (needs its facet list) with the two
  reformulations above; (iv) literature check whether this counterexample is known.
