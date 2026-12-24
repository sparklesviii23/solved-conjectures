# ALGEBRA-2, round 3: the Bracket Lemma applied to HS(d, j)

**Status: PARTIAL. Not peer reviewed.**

- New theorem (Theorem D, by hand from the independently checked Bracket Lemma of ALGEBRA-3 round 2):
  **HS(d, j) holds whenever 2j ≥ d − 2.** This replaces round 2's range j ≥ d − 4 by j ≥ ⌈(d−2)/2⌉.
  Round 2's Theorems A and B are the cases with one and two levels.
- Consequence (Corollary E): T(d) now follows from HS(d, j) for **1 ≤ j ≤ ⌊(d−3)/2⌋ only**.
  The round-2 open range "d ≥ 11, 1 ≤ j ≤ d−5" shrinks to "d ≥ 11, 1 ≤ j ≤ ⌊(d−3)/2⌋".
  Several instances that rested on computer certificates are now proved by hand: (8, 3), (9, 4), (10, 4), (10, 5).
- Barrier (Proposition F): when 2(d−2) > j(j+3), no statement about *all* up-sets with given minimum size can prove
  HS(d, j). This covers HS(d, 1) for d ≥ 5 and HS(10, 2). The open instances need the window structure of the family.
- Polarisation does not help (Section 4): Corollary 8 applied to the polarisation of m^k gives a bound of order √(nk).
  The needed bound is of order nk.
- **GAP (unchanged in kind).** HS(10, 1), and HS(d, j) for d ≥ 11 and 1 ≤ j ≤ ⌊(d−3)/2⌋. So no new value of
  ⌈n/(k+1)⌉ is settled this round. The conjecture is still proved for ⌈n/(k+1)⌉ ≤ 9 (round 2), and T(10) still
  waits only on HS(10, 1).

## 1. The two statements, exactly

**HS(d, j)** (result.md §5, result_r2.md §1). Let d ≥ 4, w = d − 1, j ≥ 1, r = (j+1)w + 1 = d + j(d−1). The family
𝒮 = 𝒮_{r,d} consists of the σ ⊆ Z_r that meet every set {t, t+1, …, t+w−1} of w cyclically consecutive points.
Equivalently, all cyclic gaps of σ are ≤ w. 𝒮 is an up-set of 2^{Z_r}.
- **Minimum size.** A member with t elements has t gaps, each ≤ w, summing to r = (j+1)w + 1. So t ≥ j + 2. Members
  of size j + 2 exist, for example with j+1 gaps of w and one gap of 1. So s₀ = j + 2.
- **HS(d, j)** says: 𝒮 is a disjoint union of Boolean intervals [F, G] with |G| ≥ d. Equivalently (round-2 form,
  used by the checker): there are pairwise disjoint intervals [F, G] ⊆ 𝒮 with |G| = d that cover every member of size
  < d. Each member of size ≥ d that is not covered is its own interval, with top size ≥ d.

**Corollary 8 and Theorem BL** (ALGEBRA-3/result_r2.md §1–2, independently checked and upheld). Rob(n; s, K) means: for every
up-set 𝒰 ⊆ 2^{[n]}, the family 𝒰 ∩ {max(s, 0) ≤ |S| ≤ K} has an interval partition with all tops of size K.
- What this covers. Members of size > K are not part of the statement; in an application each is a singleton
  interval, whose top has size > K. Members of 𝒰 of size < s are not covered at all. So Rob(n; s, K) gives a partition
  of the whole up-set with all tops ≥ K only when 𝒰 has no members of size < s (Lemma T of ALGEBRA-3, truncation).
- Theorem BL: let a ≥ 1, K ≥ 1, m = (a+1)(K−1) + 1, 1 ≤ ℓ ≤ a, s = K − ℓ ≥ 0. For every up-set 𝒰 of 2^{Z_m}, the
  greedy bottoms with the intervals I(X) = [X, X ∪ T(X)] (T(X) = the K − |X| largest elements of the bracket set
  U(X), weights a on X and −1 off X) and singletons for uncovered K-sets partition 𝒰 ∩ {s ≤ |S| ≤ K}.
- Corollary 8: Rob(n; s, s+ℓ) for n ≥ N(s, ℓ) = (ℓ+1)(s+ℓ−1) + 1. At n = N it is Theorem BL with a = ℓ.

## 2. Theorem D

**Theorem D.** Let d ≥ 4 and j ≥ 1 with 2j ≥ d − 2. Then HS(d, j) holds. An explicit partition is the one of
Theorem BL with a = j, K = d on the cycle Z_r itself.

*Proof.* If j ≥ d − 2, then s₀ = j + 2 ≥ d, and the singletons work (result.md Theorem 5.1). Let j ≤ d − 3 and put
ℓ = d − s₀ = d − j − 2 ≥ 1. The hypothesis 2j ≥ d − 2 says ℓ ≤ j. Apply Theorem BL with a = j and K = d:
- m = (a+1)(K−1) + 1 = (j+1)(d−1) + 1 = r, so the ground set is Z_r;
- 1 ≤ ℓ ≤ a, and s = K − ℓ = j + 2 ≥ 0;
- 𝒰 = 𝒮 is an up-set of 2^{Z_r}.

Theorem BL gives a partition of 𝒮 ∩ {j+2 ≤ |S| ≤ d} into intervals with tops of size exactly d (some are singleton
d-sets). 𝒮 has no members of size < j + 2 (§1). Each member of size > d is taken as a singleton. The result is a
partition of all of 𝒮 into intervals with tops of size ≥ d. Each interval lies in 𝒮 because 𝒮 is an up-set. ∎

*Remarks.*
1. Theorem BL does not use the window structure of 𝒮. Only the up-set property and the size of the ground set enter.
   The ground set Z_r and its cyclic order are those of Theorem BL; the HS windows play no role in the proof.
2. Equivalently, Corollary 8 with s = j + 2, ℓ = d − j − 2: its threshold is
   N = (ℓ+1)(d−1) + 1 = (d−j−1)(d−1) + 1, and r ≥ N is exactly j + 1 ≥ d − j − 1, i.e. 2j ≥ d − 2.
3. Round 2's Theorem A (j = d−3, ℓ = 1) and Theorem B (j = d−4, ℓ = 2 ≤ j, i.e. d ≥ 6) are the cases ℓ = 1, 2. At one
   level the intervals coincide (T(X) = U(X) = {u_X}). At two levels round 2 used the least element of U(F) at the
   bottom level, while Theorem BL uses the largest, so the two partitions differ there.
4. The round-2 "fixed-origin rule" (Observation 1) for (w, j) = (7, 3), (8, 4), (9, 5) is in the range of Theorem D
   (ℓ = 3 ≤ j). Its failure at (6, 2), i.e. (d, j) = (7, 2), is outside (ℓ = 3 > 2).

**Corollary E.** For tight (n, k) with ⌈n/(k+1)⌉ = d, sdepth(m^k) ≥ d follows from HS(d, j) for
1 ≤ j ≤ min(k, ⌊(d−3)/2⌋). So T(d) follows from HS(d, 1), …, HS(d, ⌊(d−3)/2⌋).
*Proof.* result.md Theorem 5.1 needs HS(d, j) for 1 ≤ j ≤ min(k, d−3). Theorem D supplies every j with 2j ≥ d − 2,
that is, every j ≥ ⌈(d−2)/2⌉ = ⌊(d−3)/2⌋ + 1. ∎

Status of each HS instance needed for T(d):

| d | by hand (Theorem D, incl. old A, B) | computer certificate only | open |
|---|---|---|---|
| 4 | j = 1 | — | — |
| 5 | j = 2 | j = 1 | — |
| 6 | j = 2, 3 | j = 1 | — |
| 7 | j = 3, 4 | j = 1, 2 | — |
| 8 | j = 3, 4, 5 | j = 1, 2 | — |
| 9 | j = 4, 5, 6 | j = 1, 2, 3 | — |
| 10 | j = 4, …, 7 | j = 2, 3 | **j = 1** |
| 11 | j = 5, …, 8 | — | **j = 1, …, 4** |
| 12 | j = 5, …, 9 | — | **j = 1, …, 4** |
| d ≥ 11 | ⌈(d−2)/2⌉ ≤ j ≤ d−3 | — | **1 ≤ j ≤ ⌊(d−3)/2⌋** |

New by hand this round (previously certificate only, or open): (8, 3), (9, 4), (10, 4), (10, 5), (11, 5), (11, 6),
(12, 5), (12, 6), (12, 7), and in general ⌈(d−2)/2⌉ ≤ j ≤ d − 5 for d ≥ 8.

## 3. Proposition F: a barrier for any up-set-only argument

**Proposition F.** Let d ≥ 4, 1 ≤ j ≤ d−3, s = j+2, r = (j+1)(d−1)+1. If 2(d−2) > j(j+3), then Rob(r; s, d) is
false. Hence no theorem that holds for every up-set of 2^{[r]} with minimum size ≥ j+2 can give HS(d, j).
*Proof.* Take 𝒰 = {S : |S| ≥ s}. A partition of 𝒰 ∩ {s ≤ |S| ≤ d} with tops of size d, plus singletons above d,
is a partition of P(r, s) with all tops ≥ d. By Herzog–Vladoiu–Zheng and the source upper bound used in ALGEBRA-3
(*cited* there: T(n, s) ≤ s + ⌊(n−s)/(s+1)⌋), this needs ⌊(r−s)/(s+1)⌋ ≥ d − s. Here r − s = (j+1)(d−2), so the
condition is (j+1)(d−2) ≥ (j+3)(d−j−2). That rearranges to 2(d−2) ≤ j(j+3). ∎

So HS(d, 1) for d ≥ 5, HS(d, 2) for d ≥ 8, HS(d, 3) for d ≥ 12 and HS(d, 4) for d ≥ 17 are out of reach of any
generic up-set theorem, even the best possible one. Between Theorem D (2j ≥ d−2) and the barrier
(j(j+3) ≥ 2(d−2)) there is a window where a stronger generic theorem could still help. Examples are (10, 3), (11, 3),
(11, 4), (12, 4). It would need a base better than N(s, ℓ), which is ALGEBRA-3's own open problem (its next test 1).
The smallest open instance, HS(10, 1), is far below the barrier. It needs the window structure.

## 4. Other uses of Corollary 8 (task item 2)

- **Cores.** The pieces of result.md Theorem 4.1 are the stage-0 cones (dimension exactly d) and the cores. A core
  is x^w times a family whose supports form 𝒮_{r_j, d}. So applying Corollary 8 to the cores is exactly Theorem D.
- **m^k through its polarisation.** The polarisation of m^k is a squarefree ideal in N = nk variables generated in
  degree k. Corollary 8′ gives sdepth ≥ k + ℓ only when nk ≥ (ℓ+1)(k+ℓ−1) + 1 > ℓ², so ℓ < √(nk). To come back to
  m^k one needs the polarisation identity sdepth(I^pol) = sdepth(I) + (N − n) (*cited from memory*, not looked up,
  since no literature searches were allowed). Then the target is k + ℓ ≥ n(k−1) + ⌈n/(k+1)⌉, so ℓ ≥ (n−1)(k−1).
  For k ≥ 2 and n ≥ 4 this is incompatible with ℓ² < nk, because (n−1)²(k−1)² ≥ (9n/4)(k−1)² ≥ nk there.
  For k = 1 (m itself, squarefree, s = 1, n = 2d − 1) Corollary 8 needs 2d − 1 ≥ d(d−1) + 1, false for d ≥ 3.
  **So the direct route fails.**
- **Non-tight n.** Corollary 8 has more room when the core ground sets are larger than r_j. That happens for
  n = (k+1)(d−1) + 1 + e with e ≥ 1. But Theorem 2.2's induction reduces every (n, k) to the tight case, and
  Theorem 4.1 was proved only for tight n. **GAP / next test:** a version of Theorem 4.1 for non-tight n, combined
  with Corollary 8, might settle non-tight (n, k) directly. Its cores would have r = (j+1)(d−1) + 1 + e points.

## 5. Verification

Programs (all in r3/):
- `c/hsbl.c` is a new, independent implementation of the Theorem BL rule on 𝒮. It does not share code with
  ALGEBRA-3's gen.c or with any round-2 generator. It enumerates 𝒮 level by level. It computes U(X) by the
  record-low walk and checks |U(X)| = −τ(X) (Lemma 1) on every call. T(X) is the K−|X| largest elements.
  Bottoms are decided in one of two ways:
  - mode 0: the literal definition, scanning all proper subsets X′ of X with |X′| ≥ s for a bottom with
    X ∈ I(X′);
  - mode 1: a search over the removals v with v ∈ T(Y − v) (exact when Lemma 5 holds).
  The two modes give byte-identical outputs for 10 cases up to (9, 4) (`logs/exp.log`).
- `c/check2` is round 2's independent checker `r2/c/check2.c`, unchanged. It checks four things:
  - F ⊆ G and |G| = d;
  - F hits every window;
  - all members of all intervals are pairwise distinct;
  - the number of covered members of each size s < d equals the exact number N(s) of hitting sets.

  It rejects a corrupted input: line 1000 deleted from the (8, 3) output gives three INVALID count lines
  (`logs/exp.log`, first section).

Results (`logs/bl_small.log`, `logs/bl_d10.log`; one pipe at a time):

| (d, j) | r | ℓ = d−j−2 | intervals | members < d | verdict |
|---|---|---|---|---|---|
| (4,1) | 7 | 1 | 14 | 14 | VALID |
| (5,2) | 13 | 1 | 65 | 65 | VALID |
| (6,2) | 16 | 2 | 1 028 | 1 308 | VALID |
| (6,3) | 21 | 1 | 294 | 294 | VALID |
| (7,3) | 25 | 2 | 11 270 | 12 530 | VALID |
| (7,4) | 31 | 1 | 1 302 | 1 302 | VALID |
| (8,3) | 29 | 3 | 220 574 | 276 602 | VALID |
| (8,4) | 36 | 2 | 103 500 | 109 044 | VALID |
| (8,5) | 43 | 1 | 5 676 | 5 676 | VALID |
| (9,4) | 41 | 3 | 3 691 599 | 4 186 551 | VALID |
| (9,5) | 49 | 2 | 864 402 | 888 426 | VALID |
| (9,6) | 57 | 1 | 24 453 | 24 453 | VALID |
| (10,4) | 46 | 4 | 90 289 352 | 109 668 140 | VALID (104 s; 1.0 + 1.1 GB) |
| (10,5) | 55 | 3 | 52 297 410 | 56 348 490 | VALID (49 s; 1.0 + 1.35 GB) |
| (10,6) | 64 | 2 | 6 816 040 | 6 919 000 | VALID (5 s) |

This covers every case of Theorem D with d ≤ 10 and j ≤ d − 3, except (10, 7). There r = 73 > 64, beyond the checker's
64-bit masks. The interval counts for (9, 4), (9, 5), (10, 4), (10, 5), (10, 6) equal round 2's first-fit counts, so
round 2's first-fit found the same partition sizes. Lemma 6 (unique parent) never failed: "multi-parent events 0" in
every run.

Outside the range (`logs/exp.log`). With more levels than a, the same rule gives overlapping intervals in every
tested case: (d, j, a) = (5,1,1), (6,1,1), (7,1,1), (8,1,1), (7,2,2), (7,2,1), (8,2,2), (9,2,2), (9,3,3), (9,3,2),
(6,2,1), (8,3,2). The condition ℓ ≤ a is not slack on the HS family either, even at d = 2j + 3 (one level too many).

## 6. The gap

**GAP.** These are unproved:
- HS(10, 1);
- HS(d, j) for d ≥ 11 and 1 ≤ j ≤ ⌊(d−3)/2⌋.

They are the only missing inputs for the conjecture (Corollary E with result.md Theorems 2.2 and 5.1). By
Proposition F, every instance with j(j+3) < 2(d−2) needs the window structure of 𝒮, and not just the up-set property.
That includes all j = 1, j = 2 for d ≥ 8 and j = 3 for d ≥ 12. HS(d, 1) for all d would in particular give the odd
case of the Biró–Howard–Keller–Trotter–Young theorem (result.md §5).

## 7. Failed attempts (round 3)

- The BL rule with ℓ = a + 1 or more on 𝒮 (above). Choosing a < j is worse: it fails already at ℓ = a + 1, e.g.
  (6, 2, 1) and (8, 3, 2).
- Peeling (Lemma P) inside 𝒮: removing a point leaves an up-set on r − 1 points with the same minimum size j + 2. Its
  threshold is worse, so peeling cannot lower the requirement. Fibering over a block B of points also lowers the ground
  set without lowering the levels.
- Polarisation (Section 4).

## 8. Replay

`bash ./r3/replay.sh`
- It compiles `c/hsbl.c` and `../r2/c/check2.c`.
- It writes `logs/counts.log`.
- It runs all 15 Theorem-D cases of Section 5 and the experiments.
- It writes `logs/replay.log`, ending with "VALID lines: 15".

The 15 INVALID lines in the log are expected. Three come from the corrupted-input test and 12 from the out-of-range
experiments. The run took 183 s. The peak per process was 1.37 GB, and about 2.4 GB for the (10, 5) pipe as a whole.
Only one pipe runs at a time. A single case:
`r3/run_bl.sh d j [gen_hash_log2] [check_hash_log2] [bitmap 0/1]`.

## Handoff

- **Goal:** HS(d, j) for all d and 1 ≤ j ≤ d−3, hence sdepth(m^k) = ⌈n/(k+1)⌉ for all n, k.
- **Assumptions:**
  - result.md Theorems 2.2, 4.1 and 5.1;
  - the source's upper bound;
  - ALGEBRA-3 round 2 Theorem BL and Corollary 8 (independently checked, upheld);
  - for Proposition F only, the squarefree-Veronese upper bound and HVZ (cited in ALGEBRA-3);
  - for Section 4 only, the polarisation identity (cited from memory).
- **Result:**
  - Theorem D: HS(d, j) for 2j ≥ d − 2, by hand.
  - Corollary E: T(d) ⟸ HS(d, j) for j ≤ ⌊(d−3)/2⌋.
  - Proposition F: barrier for generic up-set arguments.
  - Theorem D partitions are checked independently for all 15 feasible cases with d ≤ 10.
  - No new range of ⌈n/(k+1)⌉ is settled. It is still ≤ 9.
- **Failed attempts:** Section 7.
- **Evidence:** `r3/logs/{bl_small,bl_d10,exp,counts,replay}.log`, `r3/c/hsbl.c`, `r3/run_bl.sh`, `r3/exp.sh`.
- **Replay command:** `bash .../ALGEBRA-2/r3/replay.sh`.
- **Next test:**
  1. A hybrid in the style of ALGEBRA-3's Theorem M. Cover the low levels j+2, …, d−j−1 of 𝒮 by intervals with tops
     of size d, forming a family D that is closed under BL-parents: Z ∈ D and Z ∈ I(X) with |X| ≥ d−j imply
     X ∈ D. Theorem BL then finishes on 𝒮 ∖ D unchanged. Test first at d = 2j + 3 ((7, 2), (9, 3)), where D
     only has to absorb one level.
  2. HS(10, 1) by SAT, with levels 9–10 fixed to the BL intervals φ and the closure condition. This shrinks the model
     of result_r2.md §5.
  3. A version of Theorem 4.1 for non-tight n (Section 4).
