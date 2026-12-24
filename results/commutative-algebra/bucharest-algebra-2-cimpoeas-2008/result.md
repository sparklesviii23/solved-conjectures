# ALGEBRA-2: Cimpoeaş, sdepth(m^k) = ⌈n/(k+1)⌉ (arXiv:0808.2657)

**Status: PARTIAL.** The conjecture is proved for all n, k with ⌈n/(k+1)⌉ ≤ 8, that is for n ≤ 8(k+1).
The proof is by hand for ⌈n/(k+1)⌉ ≤ 4. For 5 ≤ ⌈n/(k+1)⌉ ≤ 8 it also uses 15 checked computer certificates.
The general case is reduced to a finite Boolean statement HS(d, j) for each d (Section 5). That statement is the
**GAP** for d ≥ 9. Not peer reviewed.

## 1. Statement

K is a field, S = K[x_1, …, x_n], m = (x_1, …, x_n), k ≥ 1. The source states (Introduction): "We conjecture that
sdepth(m^k) = ⌈n/(k+1)⌉, for any positive integer k." The ceiling brackets are lost in the PDF text, and the reading is
fixed by source Theorem 2.2. The end of Section 2 prints "≤", which is source Theorem 2.2 (proved there).

- Upper bound sdepth(m^k) ≤ ⌈n/(k+1)⌉: source Theorem 2.2 *(cited)*. It also follows from Hilbert depth (notes.md).
- The open part is the lower bound: **for all n, k ≥ 1, m^k has a Stanley decomposition whose Stanley spaces all
  have dimension ≥ ⌈n/(k+1)⌉.** Quantifiers: for every n ≥ 1 and every k ≥ 1 there exists such a decomposition.

Definitions. A Stanley space is u·K[Z] = {u·v : v a monomial in the variables Z}, where u is a monomial and Z ⊆ {x_1..x_n}.
A Stanley decomposition of a monomial ideal I is a finite partition of the set of monomials of I into Stanley spaces.
sdepth(I) is the largest d such that I has a decomposition with every |Z| ≥ d. All proofs below exhibit decompositions
directly. The Herzog–Vladoiu–Zheng poset description *(cited: source ref. [9], Theorem 2.4, as quoted in source §2)*
is used only by the computer checks. It reads: sdepth(m^k) is the largest min_i ρ(v_i) over partitions of
P = {u ∈ m^k : u | x_1^k⋯x_n^k} into intervals [u_i, v_i], where ρ(v) = #{j : x_j^k | v}.

Notation. A monomial is written as its exponent vector a ∈ ℕ^n, and |a| is its degree. Indices are cyclic mod n. Fix d ≥ 2 and put
c_i(a) = (d−1)a_i − 1 and S(a) = Σ_i c_i(a) = (d−1)|a| − n. The pair (n, k) is called *tight* for d if
n = (k+1)(d−1)+1. Then ⌈n/(k+1)⌉ = d, and S(a) = (d−1)(|a| − k − 1) − 1.

## 2. Reduction to tight pairs

**Lemma 2.1.** sdepth(m_n^k) ≥ min(n, min_{1≤t≤k} sdepth(m_{n−1}^t)). Here m_{n−1} is the maximal ideal of K[x_1..x_{n−1}].
*Proof.* Let u be a monomial in x_1..x_{n−1}. Then u·x_n^a ∈ m^k iff deg u ≥ k − a. Hence
m^k = ⊔_{a=0}^{k−1} x_n^a·m_{n−1}^{k−a} ⊔ x_n^k·K[x_1..x_n]. A decomposition of each m_{n−1}^{t}, multiplied by x_n^a,
consists of Stanley spaces of S. The last piece has dimension n. ∎

**Theorem 2.2.** Fix D ≥ 1. Suppose T(d) holds for every 2 ≤ d ≤ D. Here T(d) says: for every k ≥ 1 and
n = (k+1)(d−1)+1, sdepth(m_n^k) ≥ d. Then sdepth(m_n^k) ≥ min(D, ⌈n/(k+1)⌉) for all n, k ≥ 1.
*Proof.* Induction on n. The case n = 1 is clear. Let n ≥ 2 and e = ⌈n/(k+1)⌉. For t ≤ k we have
⌈(n−1)/(t+1)⌉ ≥ ⌈(n−1)/(k+1)⌉, and n ≥ e. So by Lemma 2.1 and induction, sdepth(m_n^k) ≥ min(D, ⌈(n−1)/(k+1)⌉).
If n ≢ 1 (mod k+1), or e = 1, this equals min(D, e). If n = (k+1)(e−1)+1 with e ≥ 2: for e ≤ D use T(e); for e > D the
bound min(D, e−1) equals D. ∎

So the conjecture for all (n, k) with ⌈n/(k+1)⌉ ≤ D (with source Theorem 2.2) follows from T(2), …, T(D).

## 3. Cycle lemma and cuts

**Lemma 3.1 (cycle lemma).** Let x_0..x_{n−1} be integers ≥ −1 with sum −r < 0. Call an index s *good* if all proper
cyclic prefix sums x_s + … + x_{s+m−1} (1 ≤ m ≤ n−1) are > −r. Then exactly r indices are good. Cutting the cycle at
the good indices gives r arcs, each with total −1 and all proper prefix sums ≥ 0. Conversely, the cut points of any
cut of the cycle into arcs with these two properties are exactly the good indices.
*Proof.* Let W be the bi-infinite walk with W(0) = 0, W(t+1) − W(t) = x_{t mod n}. Then W(t+n) = W(t) − r. s is good
iff W(t) > W(s+n) for all t ∈ (s, s+n). By periodicity this holds iff W(s) < W(t') for every t' < s (call s a record).
The walk has steps ≥ −1 and W → +∞ as t → −∞. So for each level L the first time τ(L) with W ≤ L has W = L. These
times are exactly the records, and τ(L−r) = τ(L)+n. Hence there are exactly r records per period. Between τ(L) and
τ(L−1) the walk stays ≥ L, which gives the arc property. Conversely, cut points of such a cut take values decreasing
by 1, with the walk strictly higher in between. So by induction each one is a record, and both sets have r elements per period. ∎

For |a| small enough that S(a) < 0, let G(a) be the set of good indices of c(a). Then |G(a)| = −S(a). For tight (n, k) and
|w| = k − j (0 ≤ j ≤ k), we get |G(w)| = r_j := d + j(d−1).

**Cuts.** A cut is a nonempty P ⊆ Z_n. Its arcs run from each point of P to the next one (if |P| = 1, the whole cycle).
An arc A with total T = Σ_{i∈A} c_i(a) is *valid* if three conditions hold: T ≥ −1, T ≡ −1 (mod d−1), and every
proper prefix sum of A is > T. A cut is valid if all its arcs are valid. Since every c_i ≡ −1 (mod d−1), a valid arc
has length ≡ 1 (mod d−1). The full cut Z_n is always valid.

**Lemma 3.2 (cuts ↔ cones).** P is a valid cut of a iff a = w + β with G(w) = P and β ∈ ℕ^n supported on P. In that
case w and β are determined by (a, P): β_p = (T_p + 1)/(d−1), where T_p is the total of the arc starting at p.
*Proof.* (⇐) By Lemma 3.1 the arcs of w have total −1 and proper prefixes ≥ 0. Adding (d−1)β_p at the first letter of
the arc from p adds (d−1)β_p to the total and to every prefix, so the arc is valid. (⇒) Define β as stated and put
w = a − β. If the arc has length 1, then β_p = a_p. Otherwise the length-1 prefix gives c_p(a) > T_p, so a_p > β_p.
Hence w ≥ 0. The arcs of w have total −1 and proper prefix sums > −1. By Lemma 3.1, P = G(w). ∎

**Lemma 3.3 (laminarity).** Let P, Q be valid cuts of a, and let A be a P-arc whose interior contains a point of Q.
Then both endpoints of A lie in Q, and A is the union of r' consecutive Q-arcs with r' ≥ 2 and r' ≡ 1 (mod d−1).
*Proof.* Work in the periodic lift with the walk W. A P-arc (x, x') satisfies W(t) > W(x') on (x, x') and
W(x') ≥ W(x) − 1, and W is integer valued.
(A) Let q' ∈ Q ∩ (x, x') have Q-predecessor q < x. Then x ∈ (q, q'), so W(x) > W(q'). But
W(q') > W(x') ≥ W(x) − 1, a contradiction.
(B) Let q* ∈ Q ∩ (x, x') have Q-successor q** > x'. Then W(x') > W(q**) ≥ W(q*) − 1 ≥ W(x'), a contradiction.
By (A) the first Q-point inside A has predecessor x, and by (B) the last one has successor x'. Arc lengths are
≡ 1 (mod d−1), so the lengths give r' ≡ 1 (mod d−1). ∎

**Corollary 3.4.** (i) a has at most one valid cut with exactly d points.
(ii) If P, Q are valid, then P ∩ Q is nonempty and valid. Hence there is a smallest valid cut P_min(a), contained in
every valid cut.
*Proof.* (i) Suppose |P| = |Q| = d and P ≠ Q. Some Q-point lies inside a P-arc A. By 3.3, A is split into r' ≥ d
Q-arcs, since r' ≥ 2 and r' ≡ 1 (mod d−1). So |Q∖P| ≥ d−1, and then |P∖Q| = |Q∖P| ≥ d−1. The two endpoints of A
are distinct points of P ∩ Q, so |P| ≥ d+1, a contradiction.
(ii) If neither cut contains the other, a Q-point inside a P-arc gives common endpoints, so P ∩ Q ≠ ∅. Let e < e' be
consecutive common points. If both P and Q had points in (e, e'), take the first P-point p1 there. Its Q-arc has
endpoints in P (Lemma 3.3 with the roles of P and Q swapped). These endpoints are therefore e and e', so Q has no
point in (e, e'), a contradiction. So (e, e') is an arc of P or of Q, hence valid. ∎

**Lemma 3.5 (coarsening).** Let P be a valid cut of a with arcs A_1..A_r in cyclic order and β as in 3.2, with r ≥ d+1.
P has a valid proper sub-cut iff some cyclic run (β_i, β_{i+1}, …, β_{i+d−1}) has β_i ≥ 1 and β_{i+1} = … = β_{i+d−1} = 0.
*Proof.* Let T_i = (d−1)β_i − 1. Merging consecutive arcs A_i…A_{i+m−1} (m ≥ 2) into one arc gives a valid arc iff
three conditions hold: the sum of the T's is ≥ −1, m ≡ 1 (mod d−1), and every proper suffix sum T_{i+l} + … + T_{i+m−1}
(1 ≤ l ≤ m−1) is ≤ −1. The suffix condition is exactly "prefix sums ending at arc boundaries exceed the total"; interior
prefixes then also exceed it. A proper valid sub-cut has such a block. In the block the last T is −1. If p is the last
index with β_p ≥ 1 (one exists since the total is ≥ −1), the suffix from p gives (d−1)β_p ≤ (length) − 1, so at least
d−1 zeros follow p. Conversely, the d arcs "β_i ≥ 1 followed by d−1 zeros" merge validly, with total
(d−1)(β_i−1)−1 ≥ −1. ∎

## 4. The decomposition theorem

For a subset G ⊆ Z_n with its induced cyclic order, let 𝒮(G) be the set of σ ⊆ G meeting every d−1 cyclically
consecutive elements of G.

**Theorem 4.1.** Let (n, k) be tight for d ≥ 2. Then the monomials of m^k split as the disjoint union of:
- (stage 0) for every u with |u| = k, the cone C(u) = u·K[x_i : i ∈ G(u)], which has |G(u)| = d;
- (cores) for every j = 1..k and every w with |w| = k−j: {x^w·x^β : supp β ∈ 𝒮(G(w))}, where |G(w)| = r_j = d + j(d−1).

*Proof.* Take a ∈ m^k.
(I) Suppose a has a valid cut with d points. Lemma 3.2 gives a = u + β with |u| = (n−d)/(d−1) = k, so a ∈ C(u).
Conversely, C(u) consists of the a that have G(u) as a valid d-cut. By 3.4(i) and the determinacy in 3.2, a lies in
exactly one C(u).
A valid 1-cut also puts a in stage 0. In that case a = v + βe_p with |v| = k+1 and G(v) = {p}. The length-1 prefix gives
v_p ≥ 1. Then u = v − e_p has p ∈ G(u), since its prefixes from p are those of v minus (d−1), so ≥ −(d−1) > −d.
Hence a = u + (β+1)e_p ∈ C(u).
(II) Suppose a has no valid d-cut. Then a has no valid 1-cut either. r = |P_min(a)| ≡ 1 (mod d−1), because lengths are
≡ 1 and n ≡ 1. So r ≥ 2d−1. Lemma 3.2 gives a = w + β with G(w) = P_min(a), |w| = k − j, j ≥ 1, r = r_j. P_min(a) has
no valid proper sub-cut, and β ≠ 0 because |a| ≥ k > |w|. So by Lemma 3.5 no positive entry is followed by d−1 zeros,
which means supp β ∈ 𝒮(G(w)).
Conversely, take w (|w| = k−j, j ≥ 1) and supp β ∈ 𝒮(G(w)), and put a = w + β. Then G(w) is valid and has no valid
proper sub-cut, so P_min(a) = G(w). Suppose a had a valid d-cut Q. Then Q ⊆ G(w) is impossible (it would be a proper
sub-cut), and G(w) ⊆ Q is impossible (r > d). So Q ∩ G(w) is a valid proper sub-cut, again impossible. Hence a is in
case (II). Also |a| ≥ |w| + |supp β| ≥ k − j + ⌈r_j/(d−1)⌉ = k + 2. The pair (w, β) is determined by a through P_min
and 3.2. ∎

**Example d = 2** (n = k+2), fully explicit. 𝒮(G) = {G}, so
m^k = ⊔_{|u|=k} u K[x_{G(u)}] ⊔ ⊔_{|w|<k} (x^w Π_{i∈G(w)} x_i)·K[x_{G(w)}], where |G(w)| = k + 2 − |w| ≥ 3.

## 5. Consequences; the HS statement

Let d ≥ 2, j ≥ 1, r = d + j(d−1). Let 𝒮_{r,d} = {σ ⊆ Z_r : σ meets {t, …, t+d−2} for all t}. This is an up-set.
**HS(d, j)** says: 𝒮_{r,d} is a disjoint union of Boolean intervals [σ, τ] with |τ| ≥ d.

**Theorem 5.1.** For tight (n, k), if HS(d, j) holds for all 1 ≤ j ≤ min(k, d−3), then sdepth(m^k) ≥ d.
*Proof.* Identify Z_{r_j} with G(w) by the order-preserving bijection. An interval [σ, τ] of the core of w gives the
Stanley space x^w x_σ K[x_τ] (monomials with support between σ and τ), of dimension |τ| ≥ d. Stage-0 cones have
dimension d. For j ≥ d−2 the singletons suffice, because every σ ∈ 𝒮_{r,d} has |σ| ≥ ⌈r/(d−1)⌉ = j+2 ≥ d (the
gaps of σ are ≤ d−1 and sum to r). ∎

**Proposition 5.2.** HS(d, d−3) holds for every d ≥ 4.
*Proof.* Put w = d−1 ≥ 3. Then r = (w−1)w+1, and the sets of 𝒮 of size < d have size exactly w. It suffices to match
each w-set σ injectively to a (w+1)-set τ ⊃ σ, and to take all other sets as singletons. Each σ has r − w = (w−1)² ≥ 4
supersets of size w+1, all in 𝒮. A (w+1)-set τ has gaps h_1..h_{w+1} ≤ w summing to r. Its point between h_i and
h_{i+1} is removable iff h_i + h_{i+1} ≤ w. Summing all adjacent pairs gives 2r ≤ Rw + (w+1−R)·2w, so R ≤ 4 − 2/w,
and R ≤ 3. Hall's condition holds because left degrees ≥ 4 > 3 ≥ right degrees. ∎

**Corollary 5.3 (by hand).** T(2), T(3), T(4) hold. For d = 2, 3 no HS instance is needed; for d = 4 only HS(4,1),
which is Proposition 5.2. By Theorem 2.2 and source Theorem 2.2, **sdepth(m^k) = ⌈n/(k+1)⌉ whenever
⌈n/(k+1)⌉ ≤ 4**, for all n, k.

**Corollary 5.4 (with certificates, Section 6).** HS(d, j) holds for 5 ≤ d ≤ 8 and all 1 ≤ j ≤ d−3. Hence T(5)…T(8) hold,
and **sdepth(m^k) = ⌈n/(k+1)⌉ whenever ⌈n/(k+1)⌉ ≤ 8**, for all n, k.

**GAP.** For d ≥ 9 the conjecture follows from HS(d, j) for 1 ≤ j ≤ d−4. HS(d, d−3) is Proposition 5.2. HS(9, 1) is
certified. Unproved: HS(9, 2..5) and HS(d, 1..d−4) for d ≥ 10. For each fixed d this is a finite check, but no general
proof is known here. For k = 1 Theorem 5.1 needs only HS(d, 1). So HS(d, 1) for all d would imply the
Biró–Howard–Keller–Trotter–Young theorem for odd n; conversely that theorem does not obviously give HS(d, 1).

## 6. Computations (all replayed in cyc/replay.log)

- Cycle lemma facts: lev1.py checks |G(u)| = d, {i : u_i = k} ⊆ G(u), and the degree k → k+1 bijection
  (u, i ∈ G(u)) ↦ u + e_i, for all tight (k, d) with n ≤ 11.
- Stage-0 disjointness: pairs.c, an exact pair test, for 17 tight (k, d) up to n = 15 and k = 8. Result: 0 intersecting
  pairs.
- verify_dec.py checks Theorem 4.1 by brute force on all monomials up to degree 6–8 for 10 tight (k, d): every
  monomial of degree ≥ k is represented exactly once, and none of lower degree.
- HS certificates cyc/cert/hs_r<r>_d<d>[_s<step>].txt hold hexadecimal bitmask pairs "F G". A file with _s holds orbit
  representatives under rotation by multiples of the step. They were found with CaDiCaL 2.1.2 (models hs.c, hss.c:
  truncated form, tops of size exactly d). They were checked by hscheck.c, written independently: the intervals are
  disjoint, |G| = d, F hits every window, and every hitting set of size < d (enumerated by plain combinations) is
  covered. Instances: d=4: r=7; d=5: r=9, 13; d=6: r=11, 16, 21; d=7: r=13, 19, 25, 31; d=8: r=15, 22, 29, 36, 43;
  also d=9: r=17. Certificates are 1.4 MB in total.
- End to end: build.py writes the decomposition of Theorem 4.1, using the HS certificates, as HVZ poset intervals.
  The independent poset checker ../sat/check.py accepts it for (k, d) = (1, 2..8), (2, 2..5), (3, 2..3), (4, 2), (5, 2).
  The largest checked case is n = 13, k = 2, d = 5, with 1 594 309 poset elements and 8308 intervals.
- Earlier direct SAT on the whole poset (sat/gen.py, sat/check_parts.log): sdepth ≥ d found for
  (n,k,d) = (4,2,2), (5,3,2), (6,4,2), (7,2,3), (6,2,2), and UNSAT for (4,2,3), as the upper bound predicts.
  Completions of the fixed stage-0 cones (cyc/completion_check.log) all succeed.
- Observation (hs2.c, not used): HS has slack. Its best tops are 5 for r=7, d=4 and 6 for r=9, d=5, and at least 8 for
  r=13, d=5.

Resource note: three SAT runs went over the 6 GB guideline, at about 10 GB, 9.9 GB and 7.5 GB. They were the r=22,
d=8 symmetric run (whose certificate is kept), an unsymmetric restricted r=22 run, and a restricted r=29 run. The last
two were not used. A fourth run was stopped by the system at 6.6 GB.

## 7. Failed attempts

- Rotation-symmetric partitions of the whole poset are impossible: constant vectors are fixed. Requiring cyclic windows
  for the free variables gives UNSAT for k ≥ 2.
- Grading by support, with intervals of 2^[n], fails at the empty support. Splitting off x_n level by level just
  restates the problem.
- For HS: linear quotients of the cover ideal give only dimension 3. Intervals adding points inside a single gap are
  UNSAT for j = 1 at d = 6, 7. For d = 9, j = 2..5 the models need 2.9·10⁷ to 6.6·10⁷ interval orbits (r = 25, 49
  admit no usable rotation symmetry). They were not run, for memory reasons.

## 8. Replay

`bash ./cyc/replay.sh` takes a few minutes and about
1.5 GB at peak. It compiles hscheck.c and pairs.c, runs checks (1)–(5) of Section 6, and writes all VALID / 0-failure
lines to cyc/replay.log. To regenerate a certificate: `cyc/hssrun.sh r d step 99`, after `cc -O2 -o cyc/hss cyc/hss.c`
and `cc -O2 -o cyc/hschk cyc/hscheck.c`.

## Handoff

- Goal: lower bound sdepth(m^k) ≥ ⌈n/(k+1)⌉ for all n, k. The upper bound is source Theorem 2.2.
- Assumptions: the source's Theorem 2.2 *(cited)*; HVZ *(cited)*, used only by the checkers; the reading of the lost
  ceiling brackets.
- Result: reduction to tight n (Theorem 2.2); cycle-lemma decomposition (Theorem 4.1); conjecture proved for
  ⌈n/(k+1)⌉ ≤ 4 by hand and for ⌈n/(k+1)⌉ ≤ 8 with certificates; the general case reduced to HS(d, j), 1 ≤ j ≤ d−4
  (**GAP** for d ≥ 9).
- Failed attempts: Section 7.
- Evidence: cyc/cert/*.txt, cyc/replay.log, sat/check_parts.log, cyc/completion_check.log, cyc/hs_batch.log,
  cyc/hss_batch1.log, cyc/counts9.log.
- Replay command: Section 8.
- Next test: prove HS(d, j) in general, perhaps by a lifting r → r + (d−1) in the style of ALGEBRA-30 Theorem 2, or by
  a Hall-type argument for the two-level case j = d−4. Get HS(9, 2..5) with a leaner encoding, or on a larger machine.
  Have someone else read Lemmas 3.2–3.5 and Theorem 4.1.
