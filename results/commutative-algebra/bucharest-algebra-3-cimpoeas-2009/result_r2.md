# ALGEBRA-3, round 2: Cimpoeaş Conjecture 1.6 (squarefree Veronese ideals)

**Status: PARTIAL (much extended). Not peer reviewed.**

New in this round:

- **Bracket Lemma** (Theorem BL, proved by hand). It is an explicit interval family on 2^{Z_m}, m = (a+1)(K−1)+1. The greedy
  choice of bottoms, level by level, gives an interval partition of *every* up-set, with all tops of size K, on the K−a
  levels just below K.
- **Lemma P** (peeling a point) and **Corollary 8**. For every up-set 𝒰 ⊆ 2^{[n]}, the sets of 𝒰 with size in [s, s+ℓ]
  split into intervals with tops of size s+ℓ whenever n ≥ (ℓ+1)(s+ℓ−1)+1. In ideal language: every squarefree monomial
  ideal whose generators all have degree ≥ s has sdepth ≥ s+ℓ under the same condition (Corollary 8′).
- **Theorem M.** In the tight case n = d + q(d+1): **if 2d ≥ (q−1)(q−2), then sdepth(I_{n,d}) = d+q.** In particular
  q = 4 holds for all d ≥ 3, q = 5 for all d ≥ 6, q = 6 for all d ≥ 10, and so on.
- A new computer certificate for (d,q) = (5,5), n = 35. It was the only missing input for q ≤ 5.
- **Corollary 10: Conjecture 1.6 holds for all d ≥ 1 and all 2d ≤ n ≤ 7d+5.** Before this round the range was n ≤ 5d+3
  for general d. More is known for d ≤ 4 and d ≥ 10 (table in §5).

Only "own" results are used: Theorem L, Theorem 3, Lemma R and the round-1 certificates. The d = 1 theorem from the
literature is not used.

## 0. Notation (from result.md)

P(n,d) = {S ⊆ [n] : |S| ≥ d}. T(n,d) is the largest t such that P(n,d) splits into intervals [F,G] with |G| ≥ t; by
Herzog–Vladoiu–Zheng, T(n,d) = sdepth(I_{n,d}). Put k(n,d) = d + ⌊(n−d)/(d+1)⌋. The source proves T ≤ k. Lemma T
(truncation) holds for any up-set: tops ≥ K iff levels ≤ K split into intervals with tops of size exactly K, where
leftover K-sets are singletons.

Tight case: n = d + q(d+1), k = d+q. Theorem L (round 1) gives intervals [F, F ∪ Y_F] for the d-sets F. They cover all
of levels d and d+1. The rest, R = P(n,d) ∖ L1, is an up-set of 2^{[n]} whose members have size ≥ d+2.

## 1. The Bracket Lemma

Fix integers a ≥ 1 and K ≥ 1, and put m = (a+1)(K−1)+1. The points are Z_m = {0, …, m−1}. They have the cyclic structure
and the **linear order 0 < 1 < … < m−1**. For X ⊆ Z_m, point p has weight w_X(p) = a if p ∈ X and −1 otherwise. The total
is τ(X) = (a+1)|X| − m. U(X) is the set of p such that every cyclic interval ending at p, of length 1, …, m, has
negative X-weight.

For |X| = K−i we have τ(X) = −M(i), where **M(i) = (a+1)(i−1)+1**. So τ(X) = −1 at level K−1 and τ(X) = a at level K.

Walk. W(0) = 0 and W(t+1) − W(t) = w_X(t mod m) for all t ∈ ℤ, so W(t+m) = W(t) + τ(X). The cyclic interval of length
ℓ ending at p has weight W(P+1) − W(P+1−ℓ) for any time P ≡ p.

**Lemma 1 (count).** If τ(X) = −M < 0, then |U(X)| = M. Moreover p ∈ U(X) iff P+1 is a strict record-low time
(W(P+1) < W(t) for all t ≤ P).
*Proof.* p ∈ U(X) iff W(P+1) < W(t) for t ∈ [P+1−m, P]. Because W(t−m) = W(t) + M > W(t), this is the same as
W(P+1) < W(t) for all t ≤ P. Down-steps are exactly −1, and W → +∞ as t → −∞. So τ_h := min{t : W(t) ≤ h} has
W(τ_h) = h, and the record times are exactly the τ_h. Also τ_{h−M} = τ_h + m, so there are M residues. ∎

**Lemma 2 (adding a point of U).** Let τ(X) = −M with M ≥ a+1. List U(X) cyclically from v: c_0 = v, c_1, …, c_{M−1}.
Then U(X+v) = U(X) ∖ {c_0, …, c_a}.
*Proof.* Each interval's weight goes up by a+1 if it contains v and stays the same otherwise. So U(X+v) ⊆ U(X), and
v ∉ U(X+v) because {v} now has weight a. Take p = c_j with j ≥ 1. Let V be the time ≡ v with V+1 = τ_h, so
W(V) = h+1, and let P ≡ p with P+1 ∈ (V+1, V+1+m). The intervals ending at p that contain v start at t ∈ [P+1−m, V].
By Lemma 1 the minimum of W over t ≤ V is W(V) = h+1. So p stays in U iff W(P+1) − (h+1) ≤ −(a+2), i.e.
W(P+1) ≤ h−a−1. The records in (V+1, V+1+m] have levels h−1, …, h−M, in the cyclic order c_1, …, c_{M−1}, c_0. So
W(P+1) = h−j, and p stays iff j ≥ a+1. ∎

**Lemma 3 (parents and excursions).** Let τ(Y) < 0, v ∈ Y, X = Y − v, and let V ≡ v. Then v ∈ U(X) iff
W_Y(t) ≥ W_Y(V) for all t ≤ V (V is a *weak record*). In that case let T be the first time after V with
W_Y(T) = W_Y(V). Then W_Y > W_Y(V) on (V, T). In the notation of Lemma 2 for X, the points c_1, …, c_a sit at the times
before the first passages of W_Y − W_Y(V) to a−1, …, 0, so c_a ≡ T−1. If M(X) ≥ a+2, then T − V ≤ m−1.
So the *excursion* E(v) = {positions of the times V, …, T−1} is a proper cyclic arc that starts at v and contains
c_1, …, c_a in this order.
*Proof.* For t ∈ [V+1−m, V]: W_X(V+1) − W_X(t) = W_Y(V) − W_Y(t) − 1. This is < 0 iff W_Y(t) ≥ W_Y(V). It extends to all
t ≤ V by periodicity, since τ(Y) < 0. For t ∈ (V, V+m] we have W_Y(t) − W_Y(V) = W_X(t) − W_X(V) + a + 1. The record of
W_X at level h−r (where h = W_X(V+1)) is therefore the first passage of W_Y − W_Y(V) to a−r. Record times strictly
increase, so T = τ_{h−a} ≤ τ_{h−M} − (M−a) = V+1+m−(M−a) ≤ V+m−1. ∎

**Lemma 4 (top level).** If |G| = K, at most one v ∈ G has v ∈ U(G−v).
*Proof.* Suppose v ≠ v′ both qualify. Let I = (v′, v] and J = (v, v′], so I ⊔ J = Z_m. The interval {v′} ∪ I ends at v
and has length ≤ m, so its (G−v)-weight a + w_G(I) − (a+1) is negative. Hence w_G(I) ≤ 0, and in the same way
w_G(J) ≤ 0. But w_G(I) + w_G(J) = τ(G) = a > 0. ∎

**Definition.** For K−a ≤ |X| ≤ K−1 and |X| ≥ 0, put i = K−|X| ∈ [1, a]. Let T(X) be the set of the **i largest**
elements of U(X) (|U(X)| = M(i) ≥ i), and I(X) = [X, X ∪ T(X)], with top size K.

**Lemma 5 (descent).** Let 2 ≤ i ≤ a, |X| = K−i, ∅ ≠ J ⊆ T(X) and g = max J. Then X ∪ J ∈ I(X+g).
*Proof.* Sort U(X) as u_1 < … < u_M with M = M(i), and let g = u_j with j ≥ M−i+1. The run removed by Lemma 2 is
u_j, …, u_M (at most i ≤ a points) followed by u_1, …, u_{a−M+j}. So U(X+g) = {u_{a−M+j+1}, …, u_{j−1}}. Its i−1
largest elements are u_{j−i+1}, …, u_{j−1}; this uses a(i−2) ≥ 0. These contain J−g ⊆ {u_{M−i+1}, …, u_{j−1}}. ∎

**Lemma 6 (unique parent).** Let K−a+1 ≤ |Y| ≤ K and i = K−|Y|+1. At most one v ∈ Y has Y ∈ I(Y−v), i.e.
v ∈ T(Y−v).
*Proof.* For i = 1 this is Lemma 4. Let i ≥ 2. Then τ(Y) = −M(i−1) < 0 and M(Y−v) = M(i) ≥ a+2. If v qualifies, write
v = u_j with j ≥ M−i+1. In the cyclic list from v, the step from u_M to u_1 is c_{M−j} → c_{M−j+1}, with M−j+1 ≤ i ≤ a.
So by Lemma 3 the excursion E(v) passes from u_M forward to u_1 < u_M, and therefore **contains the positions m−1 and 0**.
Now let v ≠ v′ both qualify, at times V < V′ < V+m. Both times are weak records, so W_Y(V′) ≤ W_Y(V), and hence
V′ ≥ T (the end of E(v)). The time V+m is also a weak record, so W_Y(V+m) ≤ W_Y(V′). Hence E(v′) ends by V+m. So E(v)
and E(v′) are disjoint arcs, yet both contain the position 0. This is a contradiction. ∎

**Proposition 7 (chain property).** For every Z, the sets X (with K−a ≤ |X| ≤ K−1) such that Z ∈ I(X) are totally
ordered by inclusion.
*Proof.* Let Z ∈ I(X). Put X_0 = X and X_{r+1} = X_r + max(Z ∖ X_r). By Lemma 5, Z ∈ I(X_r) for every r, so
X_{r+1} ∈ I(X_r). By Lemma 6, X_r is determined by X_{r+1}. Reading downwards from Z, every such X therefore lies on one
canonical chain Z ⊃ Z − v(Z) ⊃ ⋯. ∎

**Theorem BL.** Let 1 ≤ ℓ ≤ a and s = K−ℓ ≥ 0. Let 𝒰 ⊆ 2^{Z_m} be any up-set. Call X ∈ 𝒰 with s ≤ |X| ≤ K−1 a *bottom*
if no bottom X′ with |X′| < |X| has X ∈ I(X′) (decided level by level). Then the intervals I(X) of the bottoms, together
with singletons for the uncovered K-sets, partition 𝒰 ∩ {s ≤ |S| ≤ K}. All tops have size K.
*Proof.* Every set is covered, and every interval lies in 𝒰 because 𝒰 is an up-set. Suppose Z ∈ I(X) ∩ I(X′) for two
bottoms X ≠ X′. By Proposition 7 we may assume X ⊊ X′. Then X′ ∈ I(X), so X′ is not a bottom. ∎

The condition ℓ ≤ a is needed. The rule fails for ℓ = a+1 in every tested case with K ≥ 4 (log below), and for a = 1,
ℓ = 2 from K = 3.

## 2. Peeling, and all up-sets

Rob(n; s, K) means: for every up-set 𝒰 ⊆ 2^{[n]}, the family 𝒰 ∩ {max(s,0) ≤ |S| ≤ K} has an interval partition with
tops of size K.

**Lemma P.** Rob(n−1; s, K) ∧ Rob(n−1; max(s−1, 0), K−1) ⇒ Rob(n; s, K).
*Proof.* Split 𝒰 into 𝒰⁰ = {S ∈ 𝒰 : n ∉ S} and 𝒰¹ = {S′ : S′ ∪ {n} ∈ 𝒰}. Both are up-sets of 2^{[n−1]}. Partition each,
and add n to the intervals from 𝒰¹. ∎

**Corollary 8.** Rob(n; s, s+ℓ) holds for all s, ℓ ≥ 0 and **n ≥ N(s,ℓ) := (ℓ+1)(s+ℓ−1)+1**.
*Proof.* Induction on ℓ, then on n. The case ℓ = 0 is trivial. At n = N(s,ℓ) use Theorem BL with a = ℓ and K = s+ℓ. For
n > N use Lemma P. The first part needs N(s,ℓ) ≤ n−1. The second part needs N(s−1,ℓ) = N(s,ℓ) − (ℓ+1) ≤ n−1, or, when
s = 0, Rob(n−1; 0, ℓ−1) with N(0, ℓ−1) = (ℓ−1)² ≤ n−1. ∎
Explicitly: peel the largest point while n > N. A peeled member lowers s (not below 0) and K by one. Then apply the
top-i rule on the remaining cycle (gen.c, function itop).

**Corollary 8′.** Let J ⊆ K[x_1, …, x_n] be a squarefree monomial ideal whose generators all have degree ≥ s. Then
sdepth(J) ≥ s+ℓ whenever n ≥ (ℓ+1)(s+ℓ−1)+1. (Apply Corollary 8 to the up-set of J and use HVZ with Lemma T. We did not
search the literature for this statement; no literature searches were allowed in this round.)

## 3. Theorem M

**Theorem M.** Let d ≥ 1, q ≥ 2, n = d + q(d+1). If 2d ≥ (q−1)(q−2), then sdepth(I_{n,d}) = d+q.
*Proof.* Theorem L covers levels d and d+1 and leaves the up-set R, whose members have size ≥ d+2. Corollary 8 with
s = d+2 and ℓ = q−2 applies because N(d+2, q−2) = (q−1)(d+q−1)+1 = n − (2d − (q−1)(q−2)) ≤ n. Lemma T and the source's
upper bound finish the proof. ∎

The smallest d covered for each q: q = 4: 3; q = 5: 6; q = 6: 10; q = 7: 15; in general ⌈(q−1)(q−2)/2⌉.

## 4. The case (d,q) = (5,5), and the closure

(5,5), n = 35, k = 10, is outside Theorem M because N(7,3) = 37. We peel the points 34 and 33 as in Lemma P. The parts that
contain them need Rob(34; 6, 9) and Rob(33; 6, 9); both hold because N(6,3) = 33. The residual is R restricted to
{0..32}, with 2.18 M, 11.9 M, 37.6 M and 92.4 M sets at levels 7..10. It is partitioned by a min-conflict local search
(the method of construct/gq.c) and a maximum matching (hyb.c, seed 1). The result is a **finite certificate**, checked
by chk.c.

**Lemma 9 (closure).** Suppose every tight case (d′, q′) with q′ ≤ q₀ holds, for all d′. Then for all d and all m ≥ d,
T(m,d) ≥ d + min(q₀, ⌊(m−d)/(d+1)⌋).
*Proof.* Induction on d, then on m, using Lemma R: T(m,d) ≥ min(T(m−1,d), T(m−1,d−1)+1). The floor of (m−1, d) equals
that of m, or is q−1 ≥ q₀ when m is tight with q > q₀. Also ⌊(m−d)/d⌋ ≥ ⌊(m−d)/(d+1)⌋. ∎

**Corollary 10.** Conjecture 1.6 holds for **all d ≥ 1 and 2d ≤ n ≤ 7d+5**.
*Proof.* Take q₀ = 5:
- q ≤ 3: Theorem 3.
- q = 4: d ≥ 3 by Theorem M; d = 1, 2 by round-1 certificates.
- q = 5: d ≥ 6 by Theorem M; d = 1..4 by round-1 certificates; d = 5 by the new certificate.

Lemma 9 gives T = k whenever ⌊(n−d)/(d+1)⌋ ≤ 5, i.e. n ≤ 7d+5. ∎

## 5. Verification

Checker chk.c is written independently of the generators. It reads binary (F,G) pairs and checks F ⊆ G, |F| ≥ d, |G| = k.
It marks every member in colex-rank bitmaps, rejects any overlap or repeated top, and requires every set of levels d..k−1
to be covered. It rejected a deleted line, a duplicated line and a modified top.

| case | n | method | result | time, peak RSS |
|---|---|---|---|---|
| (3,4) | 19 | gen (Theorem M construction) | VALID, 18 411 intervals | 1 s |
| (4,4) | 24 | gen | VALID, 243 386 | 1 s |
| (5,4) | 29 | gen | VALID, 3 087 630 | 1 s |
| (6,4) | 34 | gen | VALID, 38 329 764 | 11 s |
| (7,4) | 39 | gen | VALID, 469 973 075 (new n for d = 7) | 71–101 s, 311 MB |
| (6,5) | 41 | gen | VALID, 848 318 536 (new) | 126–142 s, 565 MB |
| (5,5) | 35 | hyb (peeling + local search) | VALID, 52 497 632 (new) | 19 s, 922 MB |

(8,4), n = 44, was not run: the checker's bitmap for C(44,12) alone needs 2.6 GB, over the 4 GB budget together with
the rest.

The chain property (Nest) was checked exhaustively by nest.c for the base family, with all (a, K, ℓ = a) and m ≤ 26,
and for the recursive family at 17 parameter sets with n > N. The result is **46 OK, 0 failures with ℓ ≤ a**. The 18
failing lines all have ℓ = a+1. Log: r2/logs/nest.log and r2/logs/replay.log.

Closure (r2/logs/closure2.log, own results only). The conjecture holds for all n in these ranges:

| d | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | d ≥ 10 (checked to d = 40) |
|---|---|---|---|---|---|---|---|---|---|---|
| round 1 | ≤18 | ≤29 | ≤34 | ≤38 | ≤34 | ≤40 | ≤38 | ≤43 | 5d+3 | 5d+3 |
| round 2 | ≤18 | ≤29 | ≤34 | ≤38 | **≤40** | **≤47** | **≤54** | **≤61** | **≤68** | **≤7d+6** |

## GAP

- **GAP 1.** Tight cases with 2d < (q−1)(q−2) that have no certificate. The smallest is (5,6), n = 41. Then come (6..9, 6)
  and all of q ≥ 6 with d ≤ 9 beyond the round-1 table. Together these block the uniform range n ≤ 8d+6.
  - d = 1 alone is the Biró–Howard–Keller–Trotter–Young theorem (not used).
  - For d ≥ 5, q = 6, neither the peeling (N(d+1,4) > n−1) nor the full local search (more than 4 GB) fits.
- **GAP 2.** Corollary 8′ may be known. It was not checked against the literature.
- Lemmas 1–6, Proposition 7, Theorem BL, Lemma P, Corollaries 8 and 10, Theorem M and Lemma 9 are proved above by hand.
  They are not formalized and not peer reviewed.md: all claims upheld; one replay test with l > K removed from r2/replay.sh). The (5,5) case and the round-1 certificates are computer certificates,
  not hand proofs.

## Failed attempts (round 2)

- *Pure bracket fibers.* Use weight q on a d-subset F ⊆ S, with S∖F neutral. Every fiber through a set of R_{d+2} reaches
  down to level d+1 (min bottom size is always d+1; explore1.py). So these fibers never start in R.
- *Window statistics.* Membership in L1 is not determined by the min/max window sums of c_S (explore2.py).
- *Raney weights with b > 1* (a(d+3) − b(4d+1) = −1, square = A plus the top two of U):
  - conflicts for d = 2 (52 with the max rule, 122 with the min rule);
  - a = b = 1 (d = 1) gives 8 conflicts.
  - Only b = 1 with a ≥ 2 works (rule4.c, sq.c, raney.py). This led to the Bracket Lemma.
- *Min-rule / ℓ = a+1.* Choosing the smallest elements of U, or ℓ = a+1, violates the chain property (nest.log, probe.c).
  - With a < ℓ on the actual R, (3,5) and (4,5) have 6 636 and 101 112 conflicts.
  - With a = ℓ but n < N, U is too small.
- *Hall at two levels* (squares, then edges): the second Hall condition could not be controlled by degree counting.
  Abandoned in favour of the robust family.

## Replay

`bash ./r2/replay.sh`
It builds nest, gen, chk and hyb and runs the nest sweep, every row of the table above and the closure. It writes
r2/logs/replay.log: 0 INVALID lines, 264 s, peak about 1 GB, one job at a time.
Single runs, with a 4 GB / 20 min watchdog: `r2/run.sh d q` (gen | chk) and `r2/runh.sh d q P seed` (hyb | chk). Their
logs are r2/logs/gen_check.log and r2/logs/hyb_check.log.

## Handoff

- **Goal:** Conjecture 1.6 lower bound sdepth(I_{n,d}) ≥ ⌊(n−d)/(d+1)⌋ + d; the remaining part is the tight cases with
  q ≥ 4.
- **Assumptions:** HVZ characterization; the source's upper bound; round-1 Theorem L, Theorem 3, Lemma R and
  certificates. No literature was used.
- **Result:**
  - Proved: Bracket Lemma, Lemma P, Corollary 8/8′ (all up-sets), and Theorem M (tight cases with 2d ≥ (q−1)(q−2)).
  - Certificate: (5,5).
  - Consequence: the conjecture holds for all d and n ≤ 7d+5, and for n ≤ 7d+6 when d ≥ 10.
- **Failed attempts:** see the section above.
- **Evidence:** r2/logs/{replay,nest,gen_check,hyb_check,closure2}.log; sources r2/*.c, r2/*.py.
- **Replay command:** `bash .../ALGEBRA-3/r2/replay.sh`.
- **Next test:**
  1. Improve the base N(s,ℓ) toward the counting bound (ℓ+1)s+ℓ. One possibility is a rule for ℓ = a+1 that exploits
     the structure of R; any gain lowers the d-threshold of Theorem M.
  2. Find a certificate for (5,6), n = 41, using a residual search that stores only the members of R.
  3. Have someone else read Lemmas 2, 3 and 6.
