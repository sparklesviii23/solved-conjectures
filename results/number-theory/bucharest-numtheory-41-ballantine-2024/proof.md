# NUMTHEORY-41 — Conjecture 5 of Ballantine–Beck–Merca (arXiv 2408.13346)

Status of this file: **partial result**. Not peer reviewed. Every step that is not proved is marked **GAP**.

## 1. Definitions and exact statement

For a partition λ = (λ_1 ≥ λ_2 ≥ … ≥ λ_ℓ > 0) let e_j(λ) be the j-th elementary symmetric polynomial of its parts
(e_0 = 1, e_j(λ) = 0 for j > ℓ). For n ≥ 0 put

  e_jp(n) = Σ_{λ ⊢ n} e_j(λ),  so e_0p(n) = p(n),  e_jp(n) = 0 for n < j,

  Σ_{n,j ≥ 0} e_jp(n) y^j q^n = Π_{k ≥ 1} 1/(1 − (1 + k y) q^k)            (a part k of multiplicity m contributes (1+ky)^m).

Write a_j(n) = e_jp(n)/p(n) (the mean of e_j over the partitions of n).

**Conjecture 5** (source, §5). For all j, n > 0:
 (i)  a_j(n)² ≥ a_j(n−1) a_j(n+1);
 (ii) (a_j(n)/n)² ≥ (a_j(n−1)/(n−1)) · (a_j(n+1)/(n+1)).

Quantifiers used here: (i) for j ≥ 1, n ≥ 1; (ii) for j ≥ 1, n ≥ 2 (at n = 1 the factor a_j(0)/0 is 0/0).
In integers, (ii) at (j, n) is

  (II)  e_jp(n)² (n−1)(n+1) p(n−1) p(n+1) ≥ n² p(n)² e_jp(n−1) e_jp(n+1).

## 2. Main result

**Theorem.** Inequality (ii), and hence (i), holds at (j, n), n ≥ 2, in each of the following cases:

 1. j = 1 (equality) or n ≤ j (the right side is 0);
 2. n ≤ 4999, any j (exact computation);
 3. 2 ≤ j ≤ 13, any n (exact computation for n ≤ 47999 plus Theorem C);
 4. n ≥ max(5001, 3 j⁴), any j ≥ 2 (Theorem C, uniform form);
 5. n ≥ 5000 and n − j ≤ 300 (Theorem B).

Inequality (i) also holds at n = 1 (its right side is 0).

**GAP (not proved).** The remaining cases are n ≥ 5000 with 14 ≤ j, (n/3)^{1/4} < j < n − 300.
Exact computation shows no violation of (i) or (ii) for any j when n ≤ 4999 and none for j ≤ 13 when n ≤ 47999.
A leading-order saddle-point calculation (Section 7, not rigorous) predicts that (ii) holds in the gap with
log-margin ≈ μ·(j−1)/n², μ ≥ 0.86, for large n.

So the conjecture is **not settled**: no counterexample, a proof for every fixed j ≤ 13, a proof for every j once
n ≥ 3j⁴, and a proof near the top j ≈ n.

## 3. Elementary lemmas

**Lemma 1.** (ii) at (j, n) implies (i) at (j, n).
*Proof.* All terms are ≥ 0. If a_j(n−1)a_j(n+1) = 0 there is nothing to show. Otherwise (ii) gives
a_j(n)² ≥ a_j(n−1)a_j(n+1)·n²/(n²−1) ≥ a_j(n−1)a_j(n+1). ∎

So only (ii) is proved below.

**Lemma 2.** (a) e_1(λ) = |λ|, so a_1(n) = n and (ii) is an equality for j = 1.
(b) If n ≤ j then e_jp(n−1) = 0 and (ii), (i) hold.

**Lemma 3 (deficit representation).** Fix j ≥ 2 and let F_j(x) = p_1(x)^j/j! − e_j(x), p_1 = x_1 + x_2 + ….
Then F_j = Σ_{β} x^β/β! over exponent vectors β with |β| = j and some β_i ≥ 2, a nonnegative combination of
monomials. There are rationals δ(m) ≥ 0 (m ≥ 1), independent of k, with

  D(k) := k^j/j! − a_j(k) = E_k[F_j(λ)] = Σ_{m=1}^{k} δ(m) r_m(k),   r_m(k) := p(k−m)/p(k)   (k ≥ 0).

*Proof.* The multinomial expansion gives p_1^j/j! = Σ_{|β|=j} x^β/β!; the square-free β give e_j.
For a monomial symmetric sum with distinct indices, m̃_γ(λ) = Σ_{(i_1,…,i_r) distinct} Π_t λ_{i_t}^{γ_t}, write λ by
multiplicities m_k. A tuple of distinct positions is a map φ: {1..r} → part sizes together with, for each size k,
an ordered choice of s_k = |φ^{-1}(k)| distinct copies among the m_k copies: (m_k)_{s_k} ways. Since
Σ_{m ≥ 0} (m)_s x^m = s! x^s/(1−x)^{s+1},

  Σ_λ m̃_γ(λ) q^{|λ|} = P(q) · Σ_φ Π_t φ(t)^{γ_t} Π_k s_k! q^{k s_k}/(1−q^k)^{s_k},   P(q) = Π_k 1/(1−q^k),

and the second factor has nonnegative coefficients. F_j is a nonnegative combination of the m̃_γ, so
Σ_{λ⊢k} F_j(λ) = Σ_m δ(m) p(k−m) with δ ≥ 0; F_j(∅) = 0 gives δ(0) = 0. Divide by p(k). ∎

(Checked numerically: δ(m) ≥ 0 for m ≤ 1501, j ≤ 8.)

**Lemma 4 (pointwise domination).** For x_i ≥ 0, F_j(x) ≤ p_2(x) p_1(x)^{j−2}/(2 (j−2)!), p_2 = Σ x_i².
Hence U(k) := j! D(k)/k^j ≤ C(j,2) T_2(k), T_2(k) := E_k[p_2(λ)]/k², and 0 ≤ U(k) ≤ 1.
*Proof.* The coefficient of x^β on the right is (1/2)Σ_i β_i(β_i−1)/β! ≥ 1/β! when some β_i ≥ 2. Average over
λ ⊢ k with p_1(λ) = k. U ≤ 1 because e_j ≥ 0. ∎

## 4. The partition function

Notation: C = π√(2/3), c = C/2 = π/√6, λ_x = √(x − 1/24), y = y_x = C λ_x, g(u) = u cosh u − sinh u,

  M(x) = g(y_x)/(2√2 π λ_x³),   ℓ(x) = log M(x).

**Lemma P1 (Rademacher remainder).** For all integers k ≥ 1, |p(k) − M(k)| ≤ 1.0209 cosh(C λ_k/2).
*Proof.* *(cited)* Rademacher's convergent series (Andrews, *The Theory of Partitions*, Thm 5.1, ref. [1] of the
source): p(k) = (π√2)^{-1} Σ_{h≥1} A_h(k) √h (d/dk)[sinh(Cλ_k/h)/λ_k], with A_1 = 1 and A_h(k) a sum of φ(h) ≤ h
roots of unity. Since (d/dk)[sinh(aλ)/λ] = g(aλ)/(2λ³), the h = 1 term is M(k). From the power series,
0 ≤ g(u) ≤ (u³/3) cosh u (coefficients 2m/(2m+1)! ≤ 1/(3(2m−2)!) for m ≥ 1). So the h-th term has modulus at most
h^{3/2} (Cλ/h)³ cosh(Cλ/h)/(6√2 π λ³) = C³ cosh(Cλ/h)/(6√2 π h^{3/2}), and the sum over h ≥ 2 is at most
C³ (ζ(3/2) − 1) cosh(Cλ/2)/(6√2π) = 1.02085… cosh(Cλ/2). ∎
(Sanity check against exact p(k), k ≤ 20000: the ratio is ≤ 0.069; r2_lemmaP.log.)

Consequently, for k ≥ 299, log p(k) = ℓ(k) + ε(k) with |ε(k)| ≤ η(k) := −log(1 − 1.0209 cosh(Cλ_k/2)/M(k)),
η decreasing, η(299) ≤ 2.531·10⁻⁷, η(2500) ≤ 1.26·10⁻²⁴.

**Lemma P2 (derivatives of ℓ).** Write h₁(y) = 1 + 1/(y−1) − 3/y, τ(y) = e^{−2y}(y+1)/(y−1), T = log(1+τ).
Then ℓ(x) = y + log(y−1) − 3 log y + T(y) + const, dy/dx = C²/(2y), and

  ℓ′ = (c/λ)[h₁ + T′],  ℓ″ = (C/(4λ³))[y h₁′ − h₁ + yT″ − T′],  ℓ‴ = (C/(8λ⁵))[Q(y) + y²T‴ − 3yT″ + 3T′],
  Q = y² h₁″ − 3y h₁′ + 3h₁.

For x ≥ 299 (y ≥ 44.35):
 (a) (c/λ)(1 − 2/y − 17e^{−2y}) ≤ ℓ′(x) ≤ c/λ;
 (b) −(C/(4λ³))(1 + 10⁻³³) ≤ ℓ″(x) < 0;
 (c) 0 < ℓ‴(x) ≤ β λ⁻⁵ with β = (3C/8)(1 + 10⁻³³).
*Proof.* The three formulas are the chain rule (checked symbolically, r2_lemmaP.py). For y ≥ 44 the rational
inequalities 1 − 2/y ≤ h₁ ≤ 1 − 2/y + 1/(y(y−1)) < 1, −1 ≤ y h₁′ − h₁ ≤ −1 + 4/y < 0, 3 − 24/y ≤ Q ≤ 3 hold
(certified by clearing denominators, substituting y = 44 + u and checking coefficient signs, r2_lemmaP.py).
τ is analytic and |τ(z)| ≤ e^{−2y+2}(y+2)/(y−2) on |z − y| = 1, so by Cauchy's estimate
|T^{(k)}(y)| ≤ 17 k! e^{−2y}; then |yT″ − T′| and |y²T‴ − 3yT″ + 3T′| ≤ 110 y² e^{−2y} ≤ 10⁻³³ for y ≥ 44.35,
and T′ < 0 because τ′ < 0. ∎

**Lemma P3 (consequences).** Let K = 300 and k, k′, N integers ≥ K − 1 where needed.
 (a) ℓ is concave on [299, ∞): ℓ(N − m) ≤ ℓ(N) − m ℓ′(N).
 (b) For n ≥ 5000: p(n)² ≤ (1 + 1/n) p(n−1) p(n+1).
 (c) (tilt) For n ≥ K, n′ ≥ n and 0 ≤ m ≤ n − K: r_m(n) ≤ exp(−m (ℓ′(n) − ℓ′(n′)) + 4η(K)) r_m(n′).
 (d) |Δ² log p(k)| ≤ log 2 for k ≥ 1, where Δ² f(k) = f(k+1) + f(k−1) − 2f(k).
*Proof.* (a) from P2(b). (b) Δ² log p(n) = ∫_{−1}^{1}(1−|u|) ℓ″(n+u) du + Δ²ε(n) ≥ −C(1+10⁻³³)/(4λ_{n−1}³) − 4η(n−1),
which is ≥ −1/(n+1) ≥ −log(1 + 1/n) for n ≥ 5000. (c) log r_m(n) − log r_m(n′) =
−∫_0^m [ℓ′(n−m+u) − ℓ′(n′−m+u)] du + (four ε terms, each |·| ≤ η(K)). By P2(c) ℓ′ is convex, so
x ↦ ℓ′(x) − ℓ′(x + n′ − n) is nonincreasing and is ≥ ℓ′(n) − ℓ′(n′) for x ≤ n. (d) 1 ≤ p(k)/p(k−1) ≤ 2 for k ≥ 1
(p(k) − p(k−1) counts partitions of k without part 1, at most p(k−2)). ∎

**Lemma P4.** For N ≥ 5000, T_2(N) ≤ T̄(N, 1) where, for ν ≥ 1 and N ≥ νn,

  T̄(n, ν) = e^{2η*}[2ζ(3)/(c³ w_n³ √(νn)) + 0.6477/(c² w_n² νn)] + ζ(2) K p(K−1)/p_low(n),
  w_n = 1 − 2/y_n − 17e^{−2y_{299}},  η* = η(299),  p_low(n) = M(n) − 1.0209 cosh(Cλ_n/2).

*Proof.* E_N[p_2] = Σ_m σ_2(m) r_m(N) (the generating function of Σ_λ p_2(λ) is P(q) Σ_k k² q^k/(1−q^k)).
For m ≤ N − K, r_m(N) ≤ e^{2η*} e^{−m t}, t = ℓ′(N) (P3(a)); and Σ_m σ_2(m) e^{−mt} = Σ_k k²/(e^{kt}−1)
≤ 2ζ(3)/t³ + 0.6477/t², because f(x) = x²/(e^x − 1) is unimodal with ∫f = 2ζ(3), max f < 0.6477, and
Σ_{k≥1} t f(kt) ≤ ∫ f + t max f. Use t ≥ (c/λ_N) w_n and λ_N² ≤ N. The m > N − K part is at most
K ζ(2) N² p(K−1)/p(N). ∎

## 5. Theorem B (top band n − j ≤ 300)

For m ≥ 2d, e_{m−d}p(m) = E_d(m) := Σ_{s=0}^{d} Σ_{i=0}^{s} e_ip(s) C(m−s−i, d−s) = Σ_{t=0}^{d} γ_t C(m, d−t),
γ_t = Σ_{s≤t} Σ_{i≤s} e_ip(s) (−1)^{t−s} C(i+t−1, t−s).
*Proof.* A partition λ ⊢ m with ℓ ≥ j = m − d parts is λ_i = 1 + μ_i with μ ⊢ s = m − ℓ ≤ d and ℓ(μ) ≤ ℓ
(automatic when s ≤ m/2). Then e_j(1 + μ) = Σ_i e_i(μ) C(ℓ−i, j−i). The second form is Vandermonde's identity
C(m − a, b) = Σ_k C(m, k) C(−a, b − k). Checked against the direct expansion for m ≤ 60.

**Theorem B.** (ii) holds for all n ≥ 5000 and 1 ≤ n − j ≤ 300.
*Proof.* Let d = n − j. The three values in (II) are E_{d−1}(n−1), E_d(n), E_{d+1}(n+1) (valid since n ≥ 2d+1).
By P3(b) it suffices that G_d(n) = (n−1)E_d(n)² − n E_{d−1}(n−1) E_{d+1}(n+1) ≥ 0. For each d ≤ 300 the
polynomial G_d(5000 + x) has only nonnegative coefficients and a positive constant term (r2_band.py, exact
integer arithmetic). d = 0 is Lemma 2(b). ∎

## 6. Theorem C (fixed j, large n)

Fix j ≥ 2, n ≥ 5001, and write V(k) = j! a_j(k)/k^j = 1 − U(k) ∈ (0, 1] for k ≥ j, L_n = log(n²/(n²−1)) ≥ 1/n².

**Lemma 5.** (ii) at (j,n) ⇔ Δ² log V(n) ≤ (j−1) L_n. A sufficient condition is −Δ²U(n) ≤ (j−1) L_n V(n).
*Proof.* a_j(k)/k = k^{j−1} V(k)/j! and Δ² log k = −L_n. Concavity of log gives
log V(n±1) ≤ log V(n) + (V(n±1) − V(n))/V(n), so Δ² log V ≤ Δ²V/V = −Δ²U/V. ∎

**Lemma 6 (reduction (★)).** Let ε_m(n) = Δ² log p(n) − Δ² log p(n−m) and w_m(k) = r_m(k)/k^j. If

  (★)  n² j! [ Σ_{m=1}^{n−1} δ(m) w_m(n) ε_m(n)⁺ + 3 δ(n) w_n(n) ] ≤ j − 1,

then (ii) holds at (j, n).
*Proof.* U(k) = j! Σ_m δ(m) w_m(k). For m ≤ n−1 all three w_m(n±1), w_m(n) are > 0 and
Δ²w_m(n) ≥ w_m(n) Δ² log w_m(n) (from e^a + e^b − 2 ≥ a + b), with Δ² log w_m(n) = −ε_m(n) + j L_n.
For m = n, w_n(n−1) = 0 so −Δ²w_n(n) ≤ 2w_n(n); for m = n+1, Δ²w ≥ 0; larger m give 0. Hence
−Δ²U ≤ j! Σ_{m≤n−1} δ w_m ε_m⁺ − jL_n(U − j!δ(n)w_n(n)) + 2 j! δ(n) w_n(n). Using jL_n ≤ 1, this is
≤ (j−1)L_n(1 − U) whenever j!Σ δ w ε⁺ + 3 j! δ(n) w_n(n) ≤ (j−1)L_n, which follows from (★) and L_n ≥ 1/n². ∎

(Numerical check of (★) itself with exact data, n = 1000: the left side over (j−1) is 0.08, 0.21, 0.38, 0.58,
0.80 for j = 2..6.)

**Lemma 7 (bound for (★)).** Let K = 300, κ = 5 log 2, ν > 1, ν₂ > 1 (the script uses ν₂ ∈ {2,3,4,6}), ν₃ = 4, n′ = ⌈νn⌉. The left side of (★) is at
most B_j(n) = S1 + S2 + S3 with

  S1 = β e^{1.05κ/n + 4η*} (ν + 1/n)^j min(1, C(j,2) T̄(n,ν)) / (e c W1) + 8 η(n/2 − 3) n²,
     W1 = 1 − ν^{−1/2} − 2/y_n − 17e^{−2y_{299}} − κ λ_n/(c n)  (> 0),
  S2 = n² (n β λ_{299}^{−5} + 8η*) exp(−s₂(n/2 − 1.05) + 4η*) (ν₂ + 1/n)^j,
     s₂ = (c/λ_n)(1 − ν₂^{−1/2} − 2/y_n − 17e^{−2y_{299}}),
  S3 = 3n² exp(Kc/λ_n + 2η*) exp(−s₃(n − K) + 4η*) (ν₃(n+K)/n + 1/n)^j,
     s₃ = (c/λ_{n+K})(1 − ν₃^{−1/2} − 2/y_{n+K} − 17e^{−2y_{299}}).

*Proof.* Split m into m ≤ n/2 − 1.05 (S1), n/2 − 1.05 < m ≤ n − K (S2), n − K < m ≤ n (S3).
S1: n − m − 1 ≥ 299, so by P1–P2, ε_m(n) ≤ Δ²ℓ(n) − Δ²ℓ(n−m) + 8η(n/2 − 3) and
Δ²ℓ(n) − Δ²ℓ(n−m) = ∫(1−|u|)∫_{n−m+u}^{n+u} ℓ‴ ≤ m β λ_{n−m−1}^{−5} ≤ m β n^{−5/2} e^{κ(m+1.05)/n}
((1−x)^{−5/2} ≤ e^{κx} for 0 ≤ x ≤ 1/2). With s = ℓ′(n) − ℓ′(n′) and b = s − κ/n > 0,
m e^{κm/n} ≤ e^{sm}/(e b), and by the tilt P3(c), Σ_m δ(m) r_m(n) e^{sm} ≤ e^{4η*} D(n′) = e^{4η*} n′^j U(n′)/j!.
U(n′) ≤ min(1, C(j,2) T_2(n′)) (Lemma 4) and T_2(n′) ≤ T̄(n, ν) (P4). Finally
b ≥ (c/λ_n) W1 by P2(a) and λ_{n′} ≥ √ν λ_n, and λ_n/√n ≤ 1. The ε-error term contributes ≤ 8η n² U(n).
S2: ε_m⁺ ≤ m β λ_{n−m−1}^{−5} + 8η* ≤ n β λ_{299}^{−5} + 8η*, and Σ_{m>n/2−1.05} δ r_m(n) ≤ e^{−s(n/2−1.05)} e^{4η*} D(⌈ν₂ n⌉) with
s ≥ s₂; U ≤ 1.
S3: ε_m⁺ ≤ 2 log 2 < 3 (P3(d)); r_m(n) ≤ (p(n+K)/p(n)) r_m(n+K) ≤ e^{Kc/λ_n + 2η*} r_m(n+K) (P3(a), P2(a));
then tilt at base n+K (m ≤ (n+K) − K) to n₃ = ⌈ν₃(n+K)⌉ with s ≥ s₃; U ≤ 1. ∎

**Lemma 8 (monotonicity).** For fixed j, ν, each factor of S1, S2, S3 is nonincreasing in n ≥ 5001 (W1, w_n,
y_n, λ_n increase; (ν + 1/n)^j, T̄, e^{1.05κ/n} decrease; n² η(n/2 − 3), n³ e^{−s₂ n/2} and n² e^{Kc/λ_n − s₃ n}
decrease for n ≥ 5001 since their logarithmic derivatives are O(1/n) − Θ(1/√n)). So B_j(n₀) ≤ j − 1 implies
B_j(n) ≤ j − 1 for all n ≥ n₀.

**Theorem C.** (a) For 2 ≤ j ≤ 13, (★) and hence (ii) hold for all n ≥ n₀(j), with
n₀ = 5001 (j ≤ 6), 6216, 9512, 13947, 19749, 27075, 36296, 47548 (j = 7..13) (r2_fixedj.log; ν = 1 + θ/j with
θ chosen on a grid). With the exact check for n ≤ 47999 this proves (ii) for all n when j ≤ 13.
(b) For every j ≥ 2 and every n ≥ max(5001, 3j⁴), (ii) holds.
*Proof of (b).* For 2 ≤ j < 30, B_j(max(5001, ⌈3j⁴⌉)) ≤ 0.884 (j − 1) and Lemma 8 apply. For j ≥ 30 and
n ≥ N_j = 3j⁴, take ν = 1 + 1.4/j; then (ν + 1/n)^j ≤ e^{1.4 + 1/(3j³)}, C(j,2) T̄ ≤
e^{2η*}[ζ(3)/(c³ w³ √3) + 0.324/(c² w² 3 j²)] + (j²/2) ζ(2) K p(K−1)/p_low(N_j), and
j W1 ≥ 0.7 − 3(1.4)²/(8j) − 2j/y_{N_j} − 17 j e^{−2y_{N_j}} − κ/(c √3 j), using 1 − (1+x)^{−1/2} ≥ x/2 − 3x²/8.
Every resulting term of B_j/(j−1) decreases in j, and at j = 30 the majorant is 0.627 < 1 (r2_fixedj.py
uniform 300 3 30); it tends to ≈ 0.526. ∎

## 7. What remains, and a heuristic for it

**GAP.** n ≥ 5000, j ≥ 14 and (n/3)^{1/4} < j < n − 300. The method of Theorem C needs U(n) ≲ 2(j−1)/(3j),
and U(n) → 1 once j ≫ n^{1/4} (U ≈ 1 − exp(−C(j,2)·1.14/√n)). In that range (ii) asks for log-concavity of a
mixture a_j(n) = Σ_m c_j(m) r_m(n) of log-concave sequences, which needs control of the variance of the mixing
weights, not only their mean.

**Heuristic (not a proof).** For j = α√n, a two-variable saddle point of Π_k 1/(1−(1+ky)q^k) at
q = e^{−τ/√n}, y = wτ/√n gives log a_j(n) = (j/2) log n + √n Φ(α) + O(log n) with
G(w) = ∫_0^∞ −log(1 − (1+wx)e^{−x}) dx, τ² = G + wG′, α = wG′/τ, Φ = 2τ − α − α log(wτ) − 2π/√6.
The n²-normalized log-margin of (ii) divided by (j−1) then tends to −K(α)/(4α),
K = α²Φ″ + αΦ′ − Φ − 2α. Numerically this is 1.006 (α→0), max 1.117 (α≈0.6), min 0.868 (α≈3.1), then rises
slowly (0.899 at α≈5.7) (r2_saddle_heuristic.log). The exact data agree in shape: over 100 ≤ n ≤ 4999 the
smallest value of n²·log-margin/(j−1) is 0.908 at j = 200, n = 4999 (α ≈ 2.83).

## 8. Evidence and replay

Python: python3 -I. C: cc -O2 … -lgmp.

| file | what | log |
|---|---|---|
| r2_table.c | exact (i),(ii) for all j, n ≤ 4999 (N = 5000) | r2_table_5000.log |
| r2_cols.c | exact (i),(ii) for j ≤ 13, n ≤ 47999 | r2_cols_48000.log |
| r2_lemmaP.py | Lemma P1 constant + check vs exact p(k), P2 formulas and inequalities, η values | r2_lemmaP.log |
| r2_band.py | Theorem B certificates, d ≤ 300 | r2_band.log |
| r2_fixedj.py | Theorem C: n₀(j) and the uniform bound | r2_fixedj.log, r2_fixedj_uniform.log |
| r2_saddle_heuristic.py | Section 7 heuristic | r2_saddle_heuristic.log |

Replay:
```
cc -O2 -o r2_table r2_table.c -I/opt/homebrew/include -L/opt/homebrew/lib -lgmp && ./r2_table 5000   # ~10 min, 4.7 GB
cc -O2 -o r2_cols r2_cols.c -I/opt/homebrew/include -L/opt/homebrew/lib -lgmp && ./r2_cols 48000 13  # ~12 min
PY=python3
$PY -I r2_lemmaP.py; $PY -I r2_band.py 300 4999; $PY -I r2_fixedj.py 13 300; $PY -I r2_fixedj.py uniform 300 3 30
```

## 9. Handoff

- **Goal.** Prove or refute Conjecture 5 (i),(ii) for all j, n.
- **Assumptions.** Rademacher's series for p(n) (cited textbook fact, Andrews Thm 5.1). Floating-point evaluation
  (50 digits) of explicit closed-form bounds in r2_fixedj.py, with relative safety margin 10⁻⁶.
- **Result.** (ii) ⇒ (i). (ii) proved for: n ≤ 4999 (all j); every j ≤ 13 (all n); every j once n ≥ max(5001, 3j⁴);
  n − j ≤ 300 with n ≥ 5000. No counterexample. Open (GAP): n ≥ 5000, j ≥ 14, (n/3)^{1/4} < j < n − 300.
- **Failed attempts.** (1) Bounding a_j, a_j′, a_j″ separately loses the leading cancellation (margin is only
  (j−1)/n²). (2) Writing a_j(n) = Σ c_j(m) r_m(n) and using log-concavity of each r_m: Chebyshev's inequality goes
  the wrong way, the mixture needs a variance bound. (3) The approach of Theorem C fails when U(n) → 1, i.e.
  j ≫ n^{1/4}.
- **Evidence.** This folder, files in Section 8.
- **Replay command.** See Section 8.
- **Next test.** Make the Section 7 saddle point rigorous for j ∈ [n^{1/5}, n/4] (two-variable local limit theorem
  with explicit error, the variance condition E[(X − j)²] − (3/2)E[X] ≤ −1 for the mixing law); extend Theorem B
  analytically to n − j ≤ n/4 using Σ_d E_d(m) z^d = (1+z)^m Γ(z), Γ having radius 1/3.
