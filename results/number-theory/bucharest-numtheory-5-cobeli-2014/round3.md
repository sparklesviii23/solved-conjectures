# NUMTHEORY-5, round 3: GAP 1 and GAP 2 proved, GAP 3 reduced to an irrationality question

Status: proofs below; not peer reviewed. Builds on formula.md (exact formula, checked by an independent
second check, a separate check (not included)). Source problem: arXiv:1411.1321 (Cobeli–Zaharescu), open problem after Remark 1.1.

## 0. Results

* **Theorem 1 (GAP 1 proved).** Every gap of length g ≥ 3 at level Q satisfies Q ≤ 6g − 11. Equality holds at
  every Q ≡ 1 (mod 6), at the gaps containing 1/3 and 2/3. So the range Q ≤ 6r − 5 in formula.md Section 1 is
  proved, and C(1..999) in r3_C_values.txt are rigorous (given the code).
* **Theorem 2 (GAP 2 proved).** lim_{r→∞} C(r)/r³ = c with
  c = (π⁴/54)·M, M = Σ_{k≥1} u_k/k², u_k = Σ_{S⊆{1,…,k−1}} (−1)^{|S|} Π_p (1 − ν_p({0,k}∪S)/p²),
  where ν_p(T) is the number of residue classes mod p met by T. Equivalently Σ_{D≤X} N(D) ~ (κ/2)X² with
  κ = 6c = π⁴M/9. Numerically M = 0.38444391, κ = 4.1609258, c = 0.69348763 (rigorous bracket in Section 6).
  In particular c ≠ log 2.
* **Theorem 3 (GAP 3 reduced).** If C(r) agrees with a quasi-polynomial of period P for all large r, then κ is
  rational and κP² ∈ Z. The rigorous bracket for κ contains no rational with denominator < 988, so such a
  period would satisfy P² ≥ 988, i.e. P ≥ 32. Whether κ is irrational is **GAP 3′** (open). So GAP 3 is not
  settled.
* **Task 3.** Proposition L below gives the gap length as an explicit coprimality count along lines through
  the least-denominator fraction of the gap. No closed form of N(D) in standard arithmetic functions was found.
  Any Ehrhart-type form (lattice points of a dilated rational polytope) would make N eventually quasi-polynomial,
  so it is excluded if κ is irrational (Section 7).

## 1. Notation

Q ≥ 3. A gap at level Q is J = (a/Q, a′/Q) with 1 ≤ a < a′ ≤ Q − 1 consecutive units mod Q. The cyclic gap
across 0/1 has length 2 and is left out. Its **span** is k = a′ − a. Its **length** is g = 1 + #(F_Q ∩ J),
as in formula.md. Every fraction of F_Q inside J has denominator < Q.

* u/v: the fraction of least denominator in J. It is unique (Stern–Brocot), 2 ≤ v < Q, and u/v ≠ a/Q.
* m = uQ − av ≥ 1 and m′ = a′v − uQ ≥ 1. Then m + m′ = kv.
* T = conv{O, P, P′} with P = (Q, a), P′ = (Q, a′). The fraction b/q corresponds to the point (q, b).
* F(n) = Σ_{1≤j<n} (1 − j/n) φ(j)/j; E(n) = Σ_{1≤j<n} 2^{ω(j)}; Φ(n) = Σ_{1≤j≤n} φ(j).
* f_k(Q) = #{a ∈ Z/Q : a and a+k are units, a+1, …, a+k−1 are not}, the number of gaps of span k.

**Lemma 0 (triangle).** F_Q ∩ J corresponds exactly to the primitive lattice points in the interior of T.
*Proof.* b/q ∈ J with q ≤ Q has q < Q, so 0 < q < Q and aq/Q < b < a′q/Q. Conversely such a primitive point
gives a reduced fraction b/q ∈ J with q < Q. ∎

## 2. The line formula (Proposition L)

Fix w* = (q*, b*) ∈ Z² with v b* − u q* = 1. Then {w*, (v,u)} is a basis of Z² of determinant −1.

**Proposition L.** For j = 1, …, m − 1 let I_j⁻ be the open interval of t with q = −j q* + t v ∈ (jQ/m, Q).
For j = 1, …, m′ − 1 let I_j⁺ be the open interval of t with q = j q* + t v ∈ (jQ/m′, Q). Their lengths are
Λ_j⁻ = Q(1 − j/m)/v and Λ_j⁺ = Q(1 − j/m′)/v. Then

  g − 1 = 1 + Σ_{j=1}^{m−1} #{t ∈ I_j⁻ : gcd(t, j) = 1} + Σ_{j=1}^{m′−1} #{t ∈ I_j⁺ : gcd(t, j) = 1}.

*Proof.* Each lattice point (q,b) lies on exactly one line ℓ_i : vb − uq = i. On ℓ_i the points are
i·w* + t(v,u), t ∈ Z. Their coordinates in the unimodular basis are (i, t), so the point is primitive iff
gcd(i, t) = 1. Now take i = −j < 0. Then b < uq/v < a′q/Q holds automatically, and b > aq/Q is
(uq − j)Q > aqv, that is q·m > jQ. So the points of int T on ℓ_{−j} are those with q ∈ (jQ/m, Q). This set is
empty unless j < m. The case i = j > 0 is symmetric with m′. On ℓ₀ the points are t(v,u), and the only
primitive one is (v,u), which lies in int T because v < Q. Lemma 0 completes the proof. (The boundary values
q = jQ/m and q = Q give no points of int T.) ∎

**Lemma C (coprime counts).** An open interval of length Λ contains Λφ(j)/j + θ·2^{ω(j)} integers coprime
to j, with |θ| ≤ 1. It also contains at least Λφ(j)/j − φ(j) of them.
*Proof.* Möbius over the squarefree divisors e of j: each count of multiples of e is Λ/e + θ_e with |θ_e| ≤ 1.
For the second bound: the interval contains L ≥ Λ − 1 consecutive integers, so at least
φ(j)⌊L/j⌋ ≥ φ(j)(L − j + 1)/j ≥ φ(j)(Λ − j)/j of them are coprime to j. ∎

Summing Lemma C over j gives:

**Corollary L′ (two-sided estimate).** g − 1 = 1 + (Q/v)(F(m) + F(m′)) + θ(E(m) + E(m′)), |θ| ≤ 1.
**Corollary L″ (lower bound).** g − 1 ≥ 1 + (Q/v)(F(m) + F(m′)) − Φ(m−1) − Φ(m′−1).

**Lemma F.** (a) |F(n) − 3n/π²| ≤ 3/2 + (log n)/2 for n ≥ 1. (b) F(n) ≥ n/4 for n ≥ 2. (c) E(n) ≤ n(1 + log n).
*Proof.* (a) Expand φ(j)/j = Σ_{e|j} μ(e)/e. With n/e = L_e + θ_e, L_e = ⌊(n−1)/e⌋ and θ_e ∈ (0,1], one gets
Σ_{i≤L_e}(n − ie) = n²/(2e) − (e/2)(L_e + θ_e²). Hence
F(n) = (n/2) Σ_{e<n} μ(e)/e² − (1/2n) Σ_{e<n} μ(e)(L_e + θ_e²).
The first term is 3n/π² up to (n/2)Σ_{e≥n} e⁻² ≤ 1 (n ≥ 2). The second is at most H_{n−1}/2 ≤ (1 + log n)/2,
because L_e + θ_e² ≤ n/e. For n = 1, F(1) = 0. (b) By (a), F(n) ≥ n/4 once
(3/π² − 1/4)n ≥ 1 + (1 + log n)/2. This holds for n ≥ 67, and the difference increases for n ≥ 10. For
2 ≤ n ≤ 120, exact rational arithmetic gives F(n) ≥ n/4, with equality only at n = 2 (r3_constants.log).
(c) E(n) ≤ Σ_{j<n} τ(j) ≤ (n−1)H_{n−1}. ∎

So for every gap with g ≥ 3:

  (L‴) |g − 3kQ/π²| ≤ 2 + (Q/v)(3 + log(kv)) + kv(1 + log(kv)),

since (Q/v)·3(m + m′)/π² = 3kQ/π² exactly.

## 3. Multiplicities (Lemma S)

Let J₀ = ⌊Q/v⌋ and n_j = #{b/q ∈ F_Q ∩ J : q ≤ Q/j}, so n₁ = g − 1 and n_j = 0 for j > J₀.

**Lemma S.** (a) Σ_{j=1}^{J₀} n_j = (k(Q+1) − 2)/2.
(b) n_j ≤ 1 + (n₁ − 1)/Φ(j) for 2 ≤ j ≤ J₀.
(c) Let σ = Σ_{j≥2} 1/Φ(j) and A = (k(Q+1) − 2)/2 − J₀ + 1. If A ≥ 1, then g − 1 ≥ (A + σ)/(1 + σ).
Rigorously 1.565036 < σ < 1.565950 (r3_constants.log).
*Proof.* (a) T is a lattice triangle of area kQ/2. The sides OP and OP′ have no interior lattice points, since
P and P′ are primitive. The side PP′ has k − 1 interior lattice points. By Pick's theorem, int T has
k(Q−1)/2 lattice points, so int T ∪ (open side PP′) has (k(Q+1) − 2)/2. Each of them is i·p for a unique
primitive p = (q,b) ∈ int T and some 1 ≤ i ≤ ⌊Q/q⌋, and each such i·p lies in that set. So the total is
Σ_p ⌊Q/q_p⌋ = Σ_j n_j.
(b) Let N = ⌊Q/j⌋. Consecutive elements x = b/q < y = b′/q′ of F_N ∩ J are consecutive in F_N. For coprime
α, β ≥ 1 with α + β ≤ j, the fraction (αb + βb′)/(αq + βq′) is reduced. It lies strictly between x and y. Its
denominator is at most (α+β)N ≤ Q, so it lies in F_Q ∩ J. It is not in F_N. There are Σ_{s=2}^{j} φ(s) = Φ(j) − 1
such fractions. Distinct pairs (x,y) give disjoint sets. So n₁ ≥ n_j + (n_j − 1)(Φ(j) − 1), which is (b) when
n_j ≥ 1. If n_j = 0, (b) is trivial since n₁ ≥ 1.
(c) By (a) and (b), with τ = Σ_{j=2}^{J₀} 1/Φ(j) ≤ σ, we get n₁(1 + τ) ≥ A + τ. The map t ↦ (A + t)/(1 + t) is
non-increasing when A ≥ 1. The bound on σ: exact partial sum to j = 4000, plus a tail bound from
2Φ(n) − 1 = #{coprime pairs in [1,n]²} ≥ n²(1 − Σ_p p⁻²), with Σ_p p⁻² < 0.452257. This gives
Φ(n) ≥ 0.27387 n², so the tail is ≤ 1/(0.27387·4000). ∎

Note: Lemma S needs no information about v beyond J₀ ≤ Q/v. It gives g ≥ Q/16 for every gap with v ≥ 3.

## 4. Theorem 1 (GAP 1): Q ≤ 6g − 11

*Proof.* We need g − 1 ≥ (Q + 5)/6. Since a and a′ are units, Q even forces k ≥ 2. If v = 2 and k = 1, then Q is
odd and J = ((Q−1)/2Q, (Q+1)/2Q) has length 2 (Lemma 9). So every gap with g ≥ 3 falls in one of these cases:

(i) **k ≥ 2.** Then J₀ ≤ Q/2 and A ≥ Q/2 + 1. Lemma S(c) gives g − 1 ≥ (Q/2 + 1 + σ)/(1 + σ). This is
≥ (Q+5)/6 iff Q(2 − σ) + 1 + σ ≥ 0, which holds since σ < 2.

(ii) **k = 1, v ≥ 20.** Then A ≥ (Q+1)/2 − Q/20 ≥ 1. The required inequality 6(A + σ) ≥ (Q+5)(1+σ) follows
from Q(1.7 − σ) ≥ 2 − σ, which holds for Q ≥ 3.25.

(iii) **k = 1, v = 3.** By the symmetry x ↦ 1 − x, take u/v = 1/3. Then Q is odd and 3 ∤ Q.
* If Q = 6s+1, then a = 2s, m = 1, m′ = 2. Only the line j = 1 on the right counts. Its points are
  q ≡ 2 (mod 3), q ∈ (Q/2, Q), all primitive. There are exactly s of them among 3s+1, …, 6s. So g = s + 2,
  that is Q = 6g − 11 (equality).
* If Q = 6s+5, then a = 2s+1, m = 2, m′ = 1. The points are q ≡ 1 (mod 3) in [3s+3, 6s+4], and there are s + 1
  of them. So g = s + 3 and Q = 6g − 13.

(iv) **k = 1, 4 ≤ v ≤ 19, Q ≥ 795.** Here m + m′ = v. Corollary L″ gives
g − 1 ≥ 1 + λQ − Φ(m−1) − Φ(m′−1) with λ = (F(m) + F(v−m))/v. Exact arithmetic over all 4 ≤ v ≤ 19 and
1 ≤ m < v gives λ ≥ 5/24 > 1/6. The inequality 1 + λQ − Φ(m−1) − Φ(m′−1) ≥ (Q+5)/6 holds for
Q ≥ Q₀(v,m), and max Q₀ = 794.3 at (v,m) = (19,1) (r3_constants.log).

(v) **Q ≤ 794.** Direct enumeration of every gap for all Q ≤ 3000 finds no violation. The minimum of
6g − 11 − Q is 0, attained 998 times, exactly at Q ≡ 1 (mod 6) (r3_gap1.log). ∎

**Consequences.** (1) Every gap of length ≤ r + 1 has Q ≤ 6r − 5. So C(r) needs only levels Q ≤ 6r − 5.
(2) The run over all Q ≤ 5989 = 6·1000 − 11 (r3_gaps_5989.log) therefore gives N(3..1000) exactly. With the
Theorem it gives C(1..999) rigorously (r3_C_values.txt; C(100) = 703171, C(500) = 86959591,
C(999) = 692522582). This rests on the correctness of r2_gaps.c, which the second check cross-checked independently
for D ≤ 41. The earlier list C(1..399) agrees exactly. (3) The maximal level for each length D ≤ 1000 is
exactly 6D − 11 (r3_gaps_5989.log).

## 5. Theorem 2 (GAP 2): C(r) ~ c r³

Let G(X) = #{gaps (any level) with 3 ≤ g ≤ X} = Σ_{D=3}^{X} N(D). By formula.md,
Σ_{D=3}^{r+1}(r + 2 − D)N(D) = Σ_{m=3}^{r+1} G(m), so C(r) = Σ_{m=3}^{r+1} G(m) − (r − 1).

**Lemma M (mean values).** Let T ⊂ Z≥0 be finite and N_T(Q) = #{a ∈ Z/Q : a + t is a unit for all t ∈ T}.
Then N_T(Q) = Q Π_{p|Q}(1 − ν_p(T)/p) (CRT), and
Σ_{Q≤Y} N_T(Q) = (Y²/2) Π_p (1 − ν_p(T)/p²) + O_T(Y^{3/2}).
Hence Σ_{Q≤Y} f_k(Q) = u_k Y²/2 + O_k(Y^{3/2}), with u_k as in Section 0. Also u_k ≥ 0 and Σ_k u_k ≤ 6/π².
*Proof.* Write Π_{p|Q}(1 − ν_p/p) = Σ_{e|Q} h(e), with h(e) = μ(e) Π_{p|e} ν_p/p for squarefree e. Then
Σ_{Q≤Y} Q Σ_{e|Q} h(e) = Σ_{e≤Y} h(e)(Y²/(2e) + O(Y)). The error Y Σ_{e≤Y}|h(e)| is
≤ Y Π_{p≤Y}(1 + |T|/p) = O(Y log^{|T|} Y). The tail (Y²/2)Σ_{e>Y}|h(e)|/e ≤ (Y²/2)·Y^{−1/2}Σ_e |T|^{ω(e)}e^{−3/2}
is O(Y^{3/2}) (Rankin). The formula for f_k is inclusion–exclusion over S ⊆ {1,…,k−1}, with T = {0,k} ∪ S.
Positivity follows from f_k ≥ 0, and Σ_k f_k(Q) = φ(Q) gives the bound on Σ u_k. ∎

**Lemma X (exceptional gaps at level Q).** (B1) At most Q/K₀ gaps have span k > K₀, since the spans sum to Q.
(B2) At most V₀² gaps have v < V₀. (B3) If V ≥ 2√Q, at most 16Q²/V² gaps have v > V.
*Proof of (B3).* Such a gap misses F_V. So [a/Q, a′/Q] ⊂ (x, y) for consecutive x = b/q < y = b′/q′ in F_V,
and 1/Q < y − x = 1/(qq′). Since q + q′ > V, the smaller denominator q₀ satisfies q₀ < 2Q/V ≤ V/2, and the
larger one is ≥ V/2. The gaps inside (x,y) are disjoint and have length ≥ 1/Q, so there are at most
(y − x)Q ≤ 2Q/(q₀V) of them. At most 4q₀ consecutive pairs of F_V have smaller denominator q₀. Summing over
q₀ < 2Q/V gives ≤ 16Q²/V². ∎

**Theorem 2.** G(X)/X² → (π⁴/18)M as X → ∞, with M = Σ_k u_k/k² < ∞. Hence C(r)/r³ → c = π⁴M/54.
*Proof.* Fix K₀. Call a gap at level Q **good** if k ≤ K₀ and log²Q ≤ v ≤ Q/log²Q. For good gaps, (L‴) gives
|g − 3kQ/π²| ≤ η(Q)·Q with η(Q) = O(K₀ log(K₀Q)/log²Q) → 0. The other gaps number at most
Q/K₀ + 17 log⁴Q per level, by Lemma X with V₀ = log²Q and V = Q/log²Q (valid for Q large). By Theorem 1, every
gap with g ≤ X has Q ≤ 6X. So the non-good gaps add at most Σ_{Q≤6X}(Q/K₀ + 17 log⁴Q) + O(1) =
18X²/K₀ + O(X log⁴X) to G(X).

Fix ε > 0. For Q ≥ Q_ε, a good gap of span k satisfies the following. g ≤ X implies Q ≤ (1+ε)π²X/(3k), and
Q ≤ (1−ε)π²X/(3k) implies g ≤ X (with g ≥ 3). Each good gap of span k is counted by f_k. So by Lemma M:

  Σ_{k≤K₀} u_k (1−ε)²π⁴X²/(18k²) − 18X²/K₀ − o(X²) ≤ G(X) ≤ Σ_{k≤K₀} u_k (1+ε)²π⁴X²/(18k²) + 18X²/K₀ + o(X²).

Let X → ∞, then ε → 0 and K₀ → ∞. Since Σ_k u_k/k² converges, G(X)/X² → π⁴M/18. Finally
C(r) = Σ_{m≤r+1} G(m) − (r−1) = (π⁴M/54) r³ + o(r³). ∎

Remarks. (1) Only the Cesàro mean of N is determined: Σ_{D≤X} N(D) ~ (κ/2)X². A pointwise N(D) ~ κD would need
a local limit theorem for g; this is not proved. (2) The heuristic in formula.md Section 5 is now a theorem:
there "M = mean of Q⁻¹Σ(gap)⁻²" is the same constant, by Lemma M. (3) Data agree:
G(1000)/1000² = 2.07599 against κ/2 = 2.08046; C(999)/999³ = 0.69460 with (C(r) − c r³)/r² ≈ 1.1 for
r = 300..999 (r3_asym.log). At level Q = 16001, 1.0% of gaps deviate from 3kQ/π² by more than 0.01Q
(r3_equi.log). The share falls like 1/Q.

## 6. Theorem 3 (GAP 3 reduced) and the value of κ

**Theorem 3.** Suppose there are r₀, P and functions c₀, …, c_e of period P with C(r) = Σ_i c_i(r) r^i for
r ≥ r₀. Then κ ∈ Q and κP² ∈ Z. Moreover, for large D, N(D) = α(D)D + β(D) with α, β of period P and
mean of α equal to κ.
*Proof.* For each residue ρ mod P, p_ρ(n) = C(ρ + nP) is a polynomial in n, integer-valued for large n. So it
has rational coefficients (Lagrange interpolation at deg + 1 consecutive integers). By Theorem 2,
C(r)/r³ → c, and c > 0 since u₁ > 0. So on every class C is a cubic in r with leading coefficient c, and
cP³ ∈ Q gives c ∈ Q. Write C(r) = c r³ + c₂(r) r² + c₁(r) r + c₀(r). Then N(D) = C(D−1) − 2C(D−2) + C(D−3).
Its D²-coefficient is (Δ²c₂)(D), a P-periodic function with mean 0. N ≥ 0 forces every class coefficient to
be ≥ 0, hence 0. A P-periodic c₂ with zero second difference is constant. So N(D) = α(D)D + β(D) with α, β
P-periodic. By Theorem 2, Σ_{D≤X} N(D) ~ (κ/2)X², so the mean of α is κ. For D in a fixed class,
N(D+P) − N(D) = α(D)P is an integer. So κ = P⁻¹ Σ_{ρ mod P} α(ρ) ∈ P⁻²Z. ∎

So **C is not eventually a quasi-polynomial if κ = π⁴M/9 is irrational.** That irrationality is **GAP 3′**,
open. M is an infinite series of Euler products Π_p(1 − ν/p²). We know no method that proves such constants
irrational. Unlike densities such as 6/π², κ is a sieve constant of gaps between reduced residues, with no
visible reduction to ζ-values. Theorem 3 does not settle GAP 3.

**Numerical value (r3_M.c).** u₁ = 0.32263412 (= Π_p(1 − 2/p²)), u₂ = 0.23297719, u₃ = 0.01027841,
u₄ = 0.03621398, …. Checks: Σ_{k≤22} u_k = 0.60792710 against 6/π² = 0.60792710, and Σ k u_k = 0.99999997 → 1.
* Without the prime-tail correction (primes ≤ 10⁷ only, r3_M_raw.log), M = 0.384443914. The truncation error
  is ≤ Σ_k (k+1)/(k²·10⁷) < 5.3·10⁻⁷, and the tail for k > 22 is < 10⁻¹¹. This gives the bracket
  κ ∈ [4.1609201, 4.1609315]. It is rigorous apart from long-double rounding, which is about 10⁻¹². The least
  denominator of a rational in this bracket is 988 (r3_asym.log). By Theorem 3, a quasi-polynomial C would
  need period P with P² ≥ 988.
* With the estimated tail factor exp(−n/(P log P)) (r3_M_corr.log), M = 0.3844439098, κ = 4.160925756,
  c = 0.693487626.
* Continued fraction of κ: [4; 6, 4, 1, 2, 20, 1, 8, 1, 3, 1, 1, …]. It shows no sign of rationality.
* Earlier data estimate: 0.384442 (r2_unitgap.log, Q ≤ 10⁵). The least-squares slope of N was 4.16
  (formula.md).

**Data check of Theorem 3's conclusion.** For no period P ≤ 125 is N linear on every class mod P over
D ∈ [500, 1000] (r3_asym.log). Combined with the bracket, any quasi-polynomial would need P ≥ 32, and for P ≤ 125 a
start beyond D = 500. This is evidence, not proof.

## 7. Task 3: is there a simpler closed form?

* **What is proved.** Proposition L is a simpler exact form than Lemma 12. The gap length is 2 plus a sum,
  over at most kv lines through the least-denominator fraction u/v, of coprimality counts in intervals of length
  Q(1 − j/m)/v. For a fixed small v, each family of gaps has length quasi-linear in Q. Example (Theorem 1
  (iii)): the gap containing 1/3 at odd Q = 6s+1 or 6s+5 has length s+2 or s+3.
* **Ehrhart-type forms are excluded if κ ∉ Q.** If N(D) were, for large D, the number of lattice points of
  t·D·Π for a fixed rational polytope Π (any dimension), or any quasi-polynomial in D, then C would be
  eventually quasi-polynomial, so κ ∈ Q by Theorem 3.
* **Divisor-sum forms.** A form N(D) = Σ_{d|D} f(d) with f built from φ, σ, τ, μ was not found. formula.md's
  regressions failed, and the slope κ = π⁴M/9 involves Π_p(1 − ν/p²) for all residue patterns of the sets
  {0,k} ∪ S, not only ζ-values. A proof that no such formula exists would need a precise definition of "standard
  arithmetic function"; this is not attempted.
* **Conclusion.** The simplest exact closed form found is C(r) = Σ_{D=3}^{r+1}(r+2−D)N(D) − (r−1), with N(D)
  computed over levels Q ≤ 6D − 11 and gap lengths given by Proposition L. The leading asymptotic is
  C(r) ~ (π⁴/54) M r³.

## 8. Verification

| check | result | file |
|---|---|---|
| Prop. L, Lemma S(a,b), Cor. L′, Cor. L″, gcd criterion: all gaps g ≥ 3, Q ≤ 300 | 26949 gaps, 0 mismatches | r3_lineformula.log |
| σ bracket, F(n) ≥ n/4 (n ≤ 120 exact), λ(v,m) > 1/6 and Q₀ ≤ 794.3 | as stated | r3_constants.log |
| Q ≤ 6g − 11, all gaps, Q ≤ 3000 | 0 violations, min slack 0, 998 equalities | r3_gap1.log |
| N(3..1000) over Q ≤ 5989 (complete by Theorem 1) | max level = 6D − 11 for every D; agrees with r2 for D ≤ 400 | r3_gaps_5989.log |
| C(1..999) from the Theorem | C(1..20) published values; C(1..399) = r2_C_values.txt | r3_C_values.txt, r3_asym.log |
| u_k, M, κ, c | Σu_k → 6/π², Σku_k → 1 | r3_M_raw.log, r3_M_corr.log |
| model 3kQ/π² vs gap lengths at Q ≈ 10³..1.6·10⁴ | share with deviation > 0.01Q falls like 1/Q | r3_equi.log |

## 9. Replay

```
cd state/jobs/bucharest-unsolved/solve/NUMTHEORY-5
PY="python3 -I"
$PY r3_lineformula.py 300 > r3_lineformula.log                 # 1 min
$PY r3_constants.py > r3_constants.log                         # 1 s
cc -O2 -o r3_gap1 r3_gap1.c && ./r3_gap1 3000 > r3_gap1.log    # 15 s
cc -O2 -o r2_gaps r2_gaps.c && ./r2_gaps 5989 1000 > r3_gaps_5989.log   # 2 min
$PY r3_asym.py r3_gaps_5989.log > r3_asym.log                  # writes r3_C_values.txt
cc -O2 -o r3_M r3_M.c -lm && ./r3_M 22 10000000 0 > r3_M_raw.log && ./r3_M 22 10000000 1 > r3_M_corr.log  # 10 s
cc -O2 -o r3_equi r3_equi.c -lm && for Q in 1009 2003 4001 8009 16001 1000 2000 4000 8000 16000; do ./r3_equi $Q $Q 1; done > r3_equi.log
```

## 10. Handoff

* **Goal:** settle GAP 1–3 of formula.md (open problem of arXiv:1411.1321: a closed formula for C(r)).
* **Assumptions:** formula.md (second check-checked); standard facts on Farey sequences, Pick's theorem, Möbius
  inversion and CRT; no literature used.
* **Result:** GAP 1 proved (Q ≤ 6g − 11, sharp), so C(1..999) are rigorous. GAP 2 proved:
  C(r) ~ (π⁴M/54) r³ with an explicit sieve constant M; c = 0.69348763 ≠ log 2. GAP 3 reduced: an eventual
  quasi-polynomial of period P forces κ = π⁴M/9 ∈ P⁻²Z, with denominator ≥ 988. The irrationality of κ is open (**GAP 3′**).
  Task 3: Proposition L (line formula); no standard closed form for N(D).
* **Failed attempts:** a BCZ-map (first-return) description of gap lengths. This does not fit, because gaps
  close by arithmetic, not by return of the orbit. Fluctuation and parity arguments: N(D) mod 2 is eventually
  periodic (the self-mirror gaps at 1/2 have quasi-linear length), so parity cannot refute quasi-polynomiality.
  A direct Ω-result for G(X) − κX²/2 was not reached.
* **Evidence:** r3_*.py, r3_*.c, r3_*.log, r3_C_values.txt, r3_gaps_5989.log in this folder.
* **Replay:** Section 9.
* **Next test:** (1) GAP 3′: prove κ = π⁴M/9 irrational, or find a second-order term of G(X) of size ≫ X. Either
  would refute eventual quasi-polynomiality. (2) Prove a local limit law N(D) ~ κD. (3) Have the new proofs
  (Prop. L, Lemma S, Theorems 1–3) checked by a second check.

Not peer reviewed.
