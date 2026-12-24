# ALGEBRA-2, round 2: the statement HS(d, j)

**Status: PARTIAL. Not peer reviewed.**

- New theorem, proved by hand: **HS(d, d−4) holds for every d ≥ 6** (Theorem B). The proof is an explicit
  construction. It uses a bracket structure on the cycle (Section 2), which also gives a proof of HS(d, d−3)
  without Hall's theorem (Theorem A).
- A general reduction (Proposition C): HS(d, j) follows from a "chain property" of bracket intervals. The chain
  property holds in the two-level case j = d−4 and fails in every smaller case tested (Section 4).
- New computer certificates, each checked by a new independent checker: HS(9, j) for j = 2, 3, 4, 5, and
  HS(10, j) for j = 2, ..., 6. All 16 certificates of round 1 were re-checked with the new checker.
- Consequence: T(9) holds. So **sdepth(m^k) = ⌈n/(k+1)⌉ whenever ⌈n/(k+1)⌉ ≤ 9**, for all n, k. Round 1 had this
  for ⌈n/(k+1)⌉ ≤ 8.
- **GAP.** The general statement HS(d, j) for 1 ≤ j ≤ d−5 is not proved. The smallest open instance is HS(10, 1).
  It is the only missing piece for T(10).

The task was a general proof of HS(d, j) for all d and 1 ≤ j ≤ d−4. That was not achieved. The case j = d−4 is done
for all d. The cases j ≤ d−5 remain open in general (Section 6).

## 1. The statement

Fix d ≥ 4, put w = d−1, let j ≥ 1 and r = (j+1)w + 1 = d + j(d−1). Let 𝒮 = 𝒮_{r,d} be the family of σ ⊆ Z_r
that meet every set {t, t+1, …, t+w−1} of w cyclically consecutive points. Equivalently, all cyclic gaps of σ
(distances between cyclically consecutive elements) are ≤ w. This is the definition in result.md §5. 𝒮 is an
up-set. Its smallest members have j+2 elements.

**HS(d, j):** there are pairwise disjoint Boolean intervals [F, G] = {X : F ⊆ X ⊆ G} with F ∈ 𝒮 and |G| = d that
cover every member of 𝒮 with fewer than d elements. Members not covered stay singletons. This is equivalent to the
form in result.md, and the certificates use it.

Quantifiers. The target was: for all d ≥ 5 and all 1 ≤ j ≤ d−4, such a family exists. By result.md Theorem 5.1 and
Theorem 2.2, HS(d, j) for all 1 ≤ j ≤ d−3 gives T(d). Then T(2), …, T(D) give sdepth(m^k) = ⌈n/(k+1)⌉ for all
(n, k) with ⌈n/(k+1)⌉ ≤ D.

## 2. Bracket weights

Fix j. Give each point of Z_r a weight that depends on a set A: weight j if the point is in A, weight −1 if not. For a
cyclic interval I write w_A(I) for its total weight. The total is τ(A) = j|A| − (r − |A|) = (j+1)(|A| − w) − 1.
So τ(A) ≤ −1 when |A| ≤ w, and τ(A) = j when |A| = w+1.

**Definition.** U(A) is the set of p ∈ Z_r such that every cyclic interval ending at p, of any length 1, …, r, has
negative A-weight. (Length 1 shows that p ∉ A.) In bracket language: elements of A open j brackets, other points
close one, and U(A) is the set of closing points left unmatched.

**Lemma 1.** If τ(A) = −q < 0, then |U(A)| = q. So |U(A)| = (j+1)(w − |A|) + 1 for |A| ≤ w.
*Proof.* Let W be the walk on Z with W(0) = 0 and W(t+1) − W(t) equal to the weight of the point t mod r. Then
W(t + r) = W(t) − q. The interval ending at p of length m has weight W(p+1) − W(p+1−m). So p ∈ U(A) iff
W(p+1) < W(t) for t ∈ [p+1−r, p]. Since W(t − r) = W(t) + q, this holds iff W(p+1) < W(t) for all t ≤ p, that is,
iff p+1 is a strict record low of W. Downward steps are exactly −1, and W → +∞ as t → −∞. So each level L is
first reached at one time τ(L), and the record times are exactly these τ(L). Also τ(L − q) = τ(L) + r. Hence there
are exactly q record times per period. ∎

**Lemma 2 (monotonicity).** If A ⊆ B, then U(B) ⊆ U(A) ∖ B.
*Proof.* Weights only increase from A to B, so a negative B-weight implies a negative A-weight. U(B) ∩ B = ∅. ∎

**Lemma 3.** Let v ∈ G. Then v ∈ U(G − v) iff every cyclic interval ending at v, of length ≤ r, has G-weight ≤ j.
*Proof.* Such an interval contains v. Its (G−v)-weight is its G-weight minus j+1. ∎

For |X| = w we have τ(X) = −1. By Lemma 1, U(X) = {u_X} for a single point u_X. Put φ(X) = X ∪ {u_X}, which has
w+1 = d elements.

**Lemma 4 (φ is injective).** The map X ↦ φ(X) on w-subsets of Z_r is injective, for every j ≥ 1.
*Proof.* Suppose G = φ(X) = φ(X') with X ≠ X'. Then u = u_X and u' = u_{X'} are distinct points of G, with
X = G − u and X' = G − u'. Let I be the cyclic interval from u'+1 to u, and J the one from u+1 to u'. Then
I ⊔ J = Z_r. The interval {u'} ∪ I ends at u and has length ≤ r. By Lemma 3, j + w_G(I) ≤ j, so w_G(I) ≤ 0.
In the same way w_G(J) ≤ 0. But w_G(I) + w_G(J) = τ(G) = j > 0. ∎

## 3. The two top diagonals

**Theorem A.** HS(d, d−3) holds for every d ≥ 4. Explicitly: the intervals [X, φ(X)], for X ∈ 𝒮 with |X| = w,
work.
*Proof.* For j = w−2, the members of 𝒮 with fewer than d elements all have exactly j+2 = w elements. Each
[X, φ(X)] = {X, φ(X)} lies in 𝒮 because 𝒮 is an up-set. The tops are distinct by Lemma 4, and every X is the
bottom of its own interval. ∎
This re-proves result.md Proposition 5.2 without Hall's theorem.

**Lemma 5 (unique bracket parent).** Let w ≥ 5 and j = w−3. Let Y ∈ 𝒮 with |Y| = w. Then at most one v ∈ Y
satisfies both Y − v ∈ 𝒮 and v ∈ U(Y − v).
*Proof.* Here r = (w−2)w + 1. For x ∈ Y let g⁺(x) be the gap from x to the next element of Y, and give it slack
e⁺(x) = w − g⁺(x) ∈ [0, w−1]. For v ∈ Y let p be the previous element, g⁻(v) = g⁺(p) and e⁻(v) = e⁺(p). The w gaps
sum to r, so the slacks sum to w² − r = 2w − 1.
(i) Y − v ∈ 𝒮 iff g⁻(v) + g⁺(v) ≤ w, that is, iff e⁻(v) + e⁺(v) ≥ w.
(ii) Suppose v ∈ U(Y − v). The interval from p to v ends at v and has length g⁻(v) + 1 ≤ r. It contains two
elements of Y and g⁻(v) − 1 other points. By Lemma 3, 2j − (g⁻(v) − 1) ≤ j. So g⁻(v) ≥ j+1 = w−2, that is,
e⁻(v) ≤ 2. With (i), e⁺(v) ≥ w−2.
Now let v ≠ v' both qualify. If v' follows v directly, then the gap g⁺(v) = g⁻(v') has slack ≥ w−2 and ≤ 2, which
forces w ≤ 4. So that case is excluded, and by symmetry so is the case where v follows v' directly. Then the gaps
starting at p(v), v, p(v'), v' are four distinct gaps. Their slacks sum to at least w + w = 2w > 2w − 1. This is a
contradiction. ∎

**Theorem B.** HS(d, d−4) holds for every d ≥ 6.
*Construction (w = d−1, j = w−3).* 𝒮 has no members with fewer than w−1 elements.
- For each F ∈ 𝒮 with |F| = w−1: pick any u_F ∈ U(F) (|U(F)| = w−1 by Lemma 1; the program takes the least).
  Put X_F = F + u_F and take the interval I_F = [F, φ(X_F)] = [F, F ∪ {u_F, u_{X_F}}].
- For each X ∈ 𝒮 with |X| = w that is not one of the two middle sets of some I_F: take J_X = [X, φ(X)].

*Proof.* By Lemma 2, u_{X_F} ∈ U(F) ∖ {u_F}. So both middle sets of I_F, F + u_F and F + u_{X_F}, have the form
F + v with v ∈ U(F) and F ∈ 𝒮. By Lemma 5, F is the only such "bracket parent" of a w-set. Hence the middle sets
of different I_F are disjoint. Every top is φ of a w-set, and these w-sets are pairwise distinct: X_F for the
I_F, and X for the J_X, which are not middle sets. So the tops are distinct by Lemma 4. Members of different sizes
cannot clash, so the intervals are pairwise disjoint. Every member of 𝒮 with w−1 elements is a bottom, and every
member with w elements is either a middle set or a bottom of a J_X. All tops have d elements, and all intervals lie
in 𝒮. ∎

For d = 5 (w = 4, j = 1), Lemma 5 is false: the construction gives an overlap at 0x135. HS(5, 1) is covered by the
round-1 certificate.

**Corollary.** HS(d, j) holds for all d ≥ 5 and all j ≥ d−4. The cases are: j ≥ d−2 trivial (result.md 5.1),
j = d−3 by Theorem A, j = d−4 by Theorem B for d ≥ 6 and by certificate for d = 5.

## 4. A general reduction, and where it stops

For Y ⊆ Z_r with |Y| ≤ w, let 𝒞(Y) be the set of A ∈ 𝒮 with A ⊆ Y ⊆ A ∪ U(A). These are the bracket intervals
containing Y.

**Proposition C.** Suppose that, for (d, j), every 𝒞(Y) with Y ∈ 𝒮 and |Y| ≤ w is a chain under inclusion. Then
HS(d, j) holds.
*Proof.* Process the members of 𝒮 with fewer than d elements in order of increasing size. When F is processed
and is not yet covered, pick any V₀ ⊆ U(F) with |V₀| = w − |F|. This is possible by Lemma 1. Put
X = F ∪ V₀, so |X| = w. By Lemma 2, u_X ∈ U(F) ∖ V₀. Place I_F = [F, φ(X)]. Every member Y of I_F with |Y| ≤ w
has F ∈ 𝒞(Y).
Suppose Y ∈ I_F ∩ I_{F'} for bottoms F ≠ F', with F processed first.
- If |Y| ≤ w, then F, F' ∈ 𝒞(Y). By the chain property and |F| ≤ |F'|, F ⊊ F'. So F ⊆ F' ⊆ Y ⊆ top of I_F, and
  F' ∈ I_F. Then F' was already covered when it was processed, which is a contradiction.
- If |Y| = d, then Y is the top of both intervals, Y = φ(X_F) = φ(X_{F'}). By Lemma 4, X_F = X_{F'}, which is a
  common member of size w. That case was just excluded.
Every set is covered or becomes a bottom when it is processed. ∎

Theorem A is the case where all 𝒞(Y) are singletons. Theorem B is the case where Lemma 5 makes 𝒞(Y) a chain of
length ≤ 2. For smaller j the chain property fails, because w-sets have several bracket parents. The histograms
below count, for Y of size s+1, the parents Y − v with Y − v ∈ 𝒮 and v ∈ U(Y − v). They come from
`r2/c/share.c`; `parents: c:N` means N sets Y have exactly c such parents.
- (w, j) = (7, 2), level 6→7: up to 7 parents.
- (7, 3), level 6→7: up to 2 parents.
- (6, 2), level 4→5: up to 2 parents.
The slack argument of Lemma 5 proves uniqueness from the bottom level j+2 to the next level whenever
w < 2j + 2: the qualifying v have e⁻ ≤ w−j−1 and e⁺ ≥ j+1. It proves nothing at higher levels, and nothing for
w ≥ 2j + 2, where (6, 2) already has two parents.

**Observations (not proofs):**
1. *Fixed-origin rule, three-level case j = d−5.* Proposition C's procedure with V₀ = the w−|F| least elements of
   U(F) produces no conflict at all for (w, j) = (7, 3), (8, 4), (9, 5) (`logs/rulecp.log`). So it gives a valid
   partition there. The same rule fails for (6, 2) and for every tested j ≤ d−6. A random choice of V₀, or a
   consecutive block with a random start, fails even for (7, 3). In the cases checked, the conflicts that the
   chain property allows are removed because one of the two parents is already covered from the bottom level.
   **GAP:** a proof of HS(d, d−5) along these lines.
2. *First-fit.* Proposition C's procedure with first-fit search succeeds for every tested (d, j) with j ≥ 2 and
   d ≤ 10. When the procedure would place a conflicting interval, it tries the other subsets of U(F) of the same
   size and, rarely, an unrestricted superset. This gives the certificates of Section 5. For j = 1 the result depends on the order. In depth-first order it succeeds for d = 5..8,
   with fallbacks. It fails for d = 9, 10, 11 (at levels 7, 6, 5). In shuffled order it fails at the bottom level
   for d = 6, 7, 8. A rotation-symmetric version fails for d = 7, 9, 10, and for 2 of 4 seeds at d = 6
   (`logs/j1_greedy.log`).
3. *j = 1 is tight, j ≥ 2 is not.* The Hilbert-series bound computed in `r2/hdep.py` is the largest t with
   nonnegative greedy bottom counts. It equals w+2 = d+1 for j = 1, against the needed d. For j ≥ 2 it is much
   larger, for example about 1.8w for j = 2 and 2.5w for j = 3 (w = 9, 10). HS(d, 1) would also give the odd case of the
   Biró–Howard–Keller–Trotter–Young theorem (result.md §5). So j = 1 looks like the core difficulty.

## 5. Computations

All verdicts come from `r2/c/check2.c`, written independently of every construction program. It reads intervals
"F G" (hex; an optional rotation step expands orbit representatives) and checks four things:
- F ⊆ G and |G| = d;
- F has all cyclic gaps ≤ d−1;
- all members of all intervals are pairwise distinct (hash set, or a colex-rank bitmap for sizes < d);
- for every s < d, the number of members of size s equals N(s) = (r/s)·#{compositions of r into s parts in
  [1, d−1]}.

All members are hitting sets and pairwise distinct, so equal counts mean every hitting set of size < d is covered
exactly once. A corrupted input (1000 lines cut from a valid file) is rejected. Peak memory was ≤ 2.3 GB per
process, and each run took ≤ 2 min.

| (d, j) | r | source | check2 verdict |
|---|---|---|---|
| all 16 round-1 certificates, d ≤ 8 and (9, 1) | 7–43 | round 1 (SAT) | VALID, all 16 |
| (9, 1) | 17 | new rotation-symmetric SAT, bracket-restricted (`c/symj1.c`), `cert/hs_r17_d9_s1_bracket.txt` | VALID, 12 852 intervals |
| (6..10, d−4) | 16, 25, 36, 49, 64 | Theorem B construction `c/twolevel.c` | VALID |
| (9, 2) | 25 | first-fit `c/greedy_s.c`, piped | VALID, 574 695 intervals, 1 162 155 sets |
| (9, 3) | 33 | same | VALID, 3 220 602 / 4 462 062 |
| (9, 4) | 41 | same | VALID, 3 691 599 / 4 186 551 |
| (9, 5) | 49 | same | VALID, 864 402 / 888 426 |
| (10, 2) | 28 | same | VALID, 4 006 272 / 8 741 016 |
| (10, 3) | 37 | same | VALID, 40 148 182 / 60 103 318 |
| (10, 4) | 46 | same | VALID, 90 289 352 / 109 668 140 |
| (10, 5) | 55 | same | VALID, 52 297 410 / 56 348 490 |
| (10, 6) | 64 | `c/greedy0.c`, piped | VALID, 6 816 040 / 6 919 000 |
| (10, 1) | 19 | rotation-symmetric SAT | **not solved** (below) |

The certificates for (9, 2..5) and (10, 2..6) are not stored, because the disk is at 99%. They are regenerated
deterministically by the replay and checked on the fly through a pipe.

Lemma 5 was also checked exhaustively by `c/claimA.c`, which uses 128-bit masks and computes U directly from the
definition: d = 6, …, 12 (r up to 100; 52 007 670 sets for d = 11 and 384 725 900 for d = 12), no set with two
parents (`logs/claimA.log`). Lemmas 1, 2 and 4 were checked on all subsets for seven small (w, j) with r ≤ 17:
6205 sets, 0 violations (`r2/lemmas.py`, `logs/lemmas.log`).

HS(10, 1) attempts:
- Full rotation-symmetric bracket model: 230 345 variables, 27.6 M clauses. CaDiCaL went over 4 GB and was killed,
  with or without `--plain`.
- With levels 3–4 restricted to subsets of U(F) without 3 (level 3) or 4 (level 4) cyclically consecutive skeleton
  points: 16.7 M clauses. This restriction keeps d = 9 satisfiable. CaDiCaL with `--arena=false --plain` stayed at
  2.1 GB but did not finish in 20 min, and was stopped.
- A two-stage split (levels 3–5 first, then the rest) gets stuck at d = 9.
- Dancing-links exact cover did not finish at d = 9 within 5 min.

## 6. Consequences and the gap

- T(9) holds. Its HS inputs are: (9, 1) certificate; (9, 2), (9, 3), (9, 4) first-fit certificates; (9, 5) by
  Theorem B and by certificate; (9, 6) by Theorem A. With result.md Theorem 2.2 (D = 9) and the source's upper
  bound: **sdepth(m^k) = ⌈n/(k+1)⌉ for all n, k with ⌈n/(k+1)⌉ ≤ 9.**
- T(10) ⟸ HS(10, 1). Every other input (j = 2..7) is now established.
- **GAP:**
  - HS(10, 1);
  - HS(d, j) for d ≥ 11 and 1 ≤ j ≤ d−5.
  For each fixed d this is finite, but by d = 11 the instances have 10⁹ sets (j = 3..6), and r > 64 for j ≥ 6. A
  general proof would need a rule that avoids the incomparable bracket parents of Section 4, and the j = 1 case
  needs an idea of Biró–Howard–Keller–Trotter–Young strength.

## 7. Failed attempts (round 2)

- Splitting on one variable (sdepth(I) ≥ min of the colon and quotient parts), with the best variable chosen at
  every node: the bound is too weak already for d = 4, j = 1 (`r2/split.py`).
- Block decomposition: cut the cycle into j blocks of size w and one of size w+1, so that the condition becomes
  "min A_{i+1} ≤ max A_i". The ε-split at the extra point is UNSAT for (w, j) = (5, 1), (6, 1)
  (`r2/blocks.py`). Decision trees that query min/max per block reach only about 2j+1 (`r2/game.py`).
- Full bracket intervals [A, A ∪ U(A)] over "rigid" A overlap (`r2/rigid.py`). Unique minimal candidates fail for
  (6, 2), (4, 1), (5, 1) (`r2/cand.py`). Fixed rules (first, last, longest arc, shortest arc) give conflicts for
  w ≥ 6 (`r2/rules.py`). Skeleton patterns forcing closers after nonempty arcs are UNSAT (j = 1).
- Bracket-only intervals suffice for j = 1 at w = 5, 6, 8. This was found with symmetric models that include the
  top constraints, and the w = 8 solution is the (9, 1) certificate. Requiring a consecutive block of skeleton points
  is UNSAT at w = 7, already in a relaxed model without top constraints, so it is UNSAT in the full model too.

## 8. Replay

`bash ./r2/replay.sh`
- Compiles `c/{greedy0,greedy_s,check2,twolevel,claimA}.c`.
- Re-checks the round-1 certificates and the new (9, 1) certificate.
- Runs the Theorem B construction for d = 6..10 and the Lemma 5 check for d = 6..11.
- Regenerates and checks the d = 9 and d = 10 first-fit partitions.
- Writes `r2/logs/replay.log`: 31 VALID lines and 6 OK lines. It took 186 s, with peak 2.26 GB, one job at a
  time.

The d = 12 Lemma 5 check runs separately: `r2/c/claimA 11`, about 10 min.

Individual logs from this round are in `r2/logs/` (`check_d9_j*.log`, `check_d10_j*.log`, `twolevel_check.log`,
`claimA.log`, `rulecp.log`).

## Handoff

- **Goal:** HS(d, j) for all d and 1 ≤ j ≤ d−4, hence sdepth(m^k) = ⌈n/(k+1)⌉ for all n, k.
- **Assumptions:** result.md Theorems 2.2, 4.1 and 5.1, and the source's upper bound (cited there). No literature
  was used in this round.
- **Result:**
  - Theorem B: HS(d, d−4) for all d ≥ 6, proved by hand with an explicit construction.
  - Theorem A: an explicit proof of HS(d, d−3).
  - Proposition C: a chain-property reduction.
  - Certificates for HS(9, 2..5) and HS(10, 2..6), and an independent re-check of all round-1 certificates.
  - The conjecture now holds for ⌈n/(k+1)⌉ ≤ 9. **GAP:** HS(10, 1), and HS(d, j) for d ≥ 11 and j ≤ d−5.
- **Failed attempts:** Section 7, plus the HS(10, 1) SAT runs in Section 5.
- **Evidence:** `r2/logs/*`, `r2/cert/hs_r17_d9_s1_bracket.txt`, `r2/c/*.c`, and the round-1 certificates in
  `cyc/cert/`.
- **Replay command:** `bash .../ALGEBRA-2/r2/replay.sh`.
- **Next test:**
  1. HS(10, 1) on a machine with about 8 GB free, using `c/symj1.c 9 out.cnf out.map 4 5 3 4` and CaDiCaL
     `--arena=false`. Alternatively, a cube-and-conquer over the 15 level-3 orbits.
  2. Prove the three-level case j = d−5 with the fixed-origin rule of Section 4, Observation 1. The conflicts left
     by the chain property occur when the origin lies between u_Y and the first closer of a parent, and they appear
     to be absorbed by the bottom-level intervals.
  3. Look for a rule for j = 1 that keeps the bracket form, which suffices for w ≤ 7.
  4. Have someone else read Lemmas 4–5 and Proposition C.
