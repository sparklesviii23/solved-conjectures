# NUMTHEORY-41, round 3 — Conjecture 5 of Ballantine–Beck–Merca (arXiv 2408.13346)

Status: **partial result, gap reduced**. Not peer reviewed. Every unproved step is marked **GAP**.
Notation, Lemmas 1–8, P1–P4, Theorems B and C are those of proof.md (round 2) and are not repeated.
Throughout, e_jp(n) = Σ_{λ⊢n} e_j(λ), a_j(n) = e_jp(n)/p(n), d = n − j, and (ii) at (j, n) is

  (ii)  a_j(n−1) a_j(n+1) / a_j(n)² ≤ (n² − 1)/n².

(ii) implies (i) (proof.md, Lemma 1).

## 1. What this round proves

**Theorem T (half band).** For every n ≥ 5000 and every j with 301 ≤ n − j ≤ (n − 1)/2, (ii) holds.

Together with Theorem B (n − j ≤ 300) and Lemma 2(b) (j ≥ n): **(ii) holds for all n ≥ 5000 and all
j ≥ (n + 1)/2.**

**Theorem C′ (fixed j, sharper threshold).** For every j ≥ 14 and every n ≥ max(5001, 1.6 j⁴), (ii) holds.
Moreover for 14 ≤ j ≤ 40, (ii) holds for all n ≥ n₀(j) with

| j | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 22 | 25 | 30 | 35 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| n₀(j) | 61222 | 77632 | 97050 | 119711 | 146200 | 176910 | 212073 | 297246 | 469468 | 909556 | 1597819 | 2618023 |

(all values j = 14..40 in r3_fixedj_40.log; n₀(j)/j⁴ falls from 1.59 at j = 14 to 1.02 at j = 40).

**Combined status of (ii) (hence of (i)).** Proved for
 1. n ≤ 4999, all j (round 2, exact);
 2. 2 ≤ j ≤ 13, all n (round 2);
 3. j ≥ 14 and n ≥ n₀(j) (table above for j ≤ 40, n₀(j) = max(5001, ⌈1.6 j⁴⌉) for j > 40) (Theorem C′);
 4. n ≥ 5000 and j ≥ (n + 1)/2 (Theorems B and T);
 5. j = 1 (equality), j ≥ n (right side 0).

**GAP (not proved).** n ≥ 5000, 14 ≤ j ≤ n/2 and n < n₀(j); roughly (n/1.6)^{1/4} < j ≤ n/2.
Round 2's gap was (n/3)^{1/4} < j < n − 300. No counterexample is known (exact search: none for n ≤ 4999).

## 2. The band representation for j ≥ (n+1)/2

**Lemma T1.** Let m ≥ 1 and 0 ≤ j ≤ m with m − j ≤ m/2. Then

  e_jp(m) = Σ_{s=0}^{m−j} Σ_{i=0}^{min(s,j)} e_ip(s) · C(m − s − i, j − i).

*Proof.* A partition λ ⊢ m with ℓ ≥ j parts is written λ_t = 1 + μ_t (t ≤ ℓ) with μ ⊢ s = m − ℓ ≤ m − j and
ℓ(μ) ≤ ℓ. Since s ≤ m/2, s ≤ m − s = ℓ, so the condition ℓ(μ) ≤ ℓ is automatic and every μ ⊢ s occurs.
Expanding Π_{t∈S}(1 + μ_t) over j-subsets S of the ℓ positions gives e_j(1 + μ) = Σ_i e_i(μ) C(ℓ − i, j − i)
and ℓ − i = m − s − i. Partitions with fewer than j parts have e_j = 0. ∎
(Checked against the direct table for all m ≤ 262, r3_topT_check.log.)

Fix n ≥ 5000, j with d = n − j, 301 ≤ d ≤ (n−1)/2, and put δ = d/n < 1/2. Lemma T1 applies at m = n − 1, n,
n + 1 (m − j = d − 1, d, d + 1 ≤ m/2). Let B_m(s,i) = C(m − s − i, j − i) and f(m) = e_jp(m). On the index set
I = {(s, i): 0 ≤ i ≤ s ≤ d} (note i ≤ s ≤ d < j) define the probability

  π(s,i) = e_ip(s) B_n(s,i) / f(n).

Since B_{n−1}(d, i) = C(j − 1 − i, j − i) = 0, f(n−1) = Σ_I e_ip(s) B_{n−1}; and
f(n+1) = Σ_I e_ip(s) B_{n+1} + New, New = Σ_i e_ip(d+1) (the terms s = d + 1, for which B_{n+1} = 1).
With h = g⁺ = B_{n+1}/B_n and g⁻ = B_{n−1}/B_n on I,

  g⁺ = (n + 1 − s − i)/(d + 1 − s),   g⁻ = (d − s)/(n − s − i),   g⁺g⁻ = 1 − c,  c = (j − i)/((d + 1 − s)(n − s − i)),

and Q := f(n−1) f(n+1)/f(n)² = E_π[g⁻] (E_π[g⁺] + ν), ν = New/f(n).

**Lemma T2 (mixture inequality).** Let G = (n+1)/(d+1) and X = h/G. Then X ≥ 1 on I, 0 ≤ g⁻ ≤ 1, and

  Q ≤ 1 + Var_π(X) − (j − E_π i)/(n(d+1)) + ν.

*Proof.* X − 1 = u := (s j − i(d+1))/((n+1)(d+1−s)) ≥ 0 because i ≤ s and j ≥ d + 1. g⁻ ≤ 1 is
C(a−1, b) ≤ C(a, b). Since g⁻ = (1 − c)/h, E[g⁺]E[g⁻] = E[h]E[1/h] − E[h]E[c/h]. With Y = X/E X (E Y = 1),
E[h]E[1/h] = E[Y]E[1/Y] = E[1/Y] = 1 + E[(Y − 1)²/Y] (from 1/Y = 1 − (Y−1) + (Y−1)²/Y), and
E[(Y−1)²/Y] = E[(X − EX)²/X]/EX ≤ Var(X), since X ≥ 1 and EX ≥ 1. Next
c/h = (j − i)/((n − s − i)(n + 1 − s − i)) ≥ (j − i)/(n(n+1)) and E[h] ≥ G, so
E[h]E[c/h] ≥ G (j − E i)/(n(n+1)) = (j − E i)/(n(d+1)). Finally E[g⁻]ν ≤ ν. ∎
(The identity Q = E[g⁻](E[g⁺] + ν), X ≥ 1 and the inequality of Lemma T2 are checked exactly with rational
arithmetic at ten (n, j) pairs with n ≤ 523, r3_topT_check.log.)

**Lemma T3 (pointwise bounds).** On I put R(s,i) = B_n(s,i)/C(n,d) = (d)_s (j)_i/(n)_{s+i} (falling factorials).
 (a) R(s,i) ≤ δ^s y_s^i with y_s = j/(n − s) = (1−δ)/(1 − s/n) ≤ 1.
 (b) R(s,i) ≤ δ^s exp(−(1−δ) s(s−1)/(2d)) · 1.
 (c) R(s,i) ≥ δ^s (1−δ)^i (1 − s(s−1)/(2d) − i(i−1)/(2j)).
 (d) n(d+1)u² ≤ 4(1−δ)² s²/δ if s ≤ d/2, and n(d+1)u² ≤ n(d+1) s² if s > d/2.
*Proof.* (n)_{s+i} = (n)_s (n−s)_i. (a): (d − t)/(n − t) ≤ d/n, and (j − t)/(n − s − t) is nonincreasing in t
(because j ≤ n − s), hence ≤ j/(n − s). (b): log((1 − t/d)/(1 − t/n)) ≤ −(t/d − t/n) (convexity of −log(1−x)),
summed over t < s, with 1/d − 1/n = (1−δ)/d; and (j)_i/(n−s)_i ≤ 1. (c): (d−t)/(n−t) ≥ δ(1 − t/d),
(j − t)/(n − s − t) ≥ (1−δ)(1 − t/j), and Π(1 − x_t) ≥ 1 − Σ x_t for x_t ∈ [0, 1].
(d): u ≤ s j/((n+1)(d+1−s)); for s ≤ d/2, d + 1 − s ≥ (d+1)/2, so n(d+1)u² ≤ 4 s² j²/(n(d+1)) ≤ 4 s² j²/(nd)
= 4(1−δ)² s²/δ; for s > d/2 use d + 1 − s ≥ 1 and j < n + 1. ∎

**Lemma T4 (the partition function).** With ρ_n = 1/n² + C(1 + 10⁻³³)/(4 λ_{n−1}³) + 4 η(n−1),
(1 − 1/n²) p(n−1)p(n+1)/p(n)² ≥ 1 − ρ_n for n ≥ 5000, and n(d+1)ρ_n ≤ 1 + δ + 1/5000 +
0.6413·(1 + 10⁻³³)·1.0004·(δ√n + 1/√n) + 10⁻²⁰.
*Proof.* proof.md P3(b) gives Δ² log p(n) ≥ −C(1+10⁻³³)/(4λ_{n−1}³) − 4η(n−1); use e^x ≥ 1 + x and
(1 − a)(1 − b) ≥ 1 − a − b. Then n/λ_{n−1}³ ≤ 1.0004/√n for n ≥ 5000, d + 1 ≤ δn + 1, and
4n²η(n−1) ≤ 4·5000²·η(4999) = 7.4·10⁻²⁸ (n² η(n−1) decreases for n ≥ 5000 since η(k) ≍ k e^{−Cλ_k/2}).
The leading 1 is spare. ∎

**Proposition T5 (sufficient condition).** (ii) holds at (j, n) if

  (T)  A1 + A2 + A3 + A4 + A5 ≤ j,

A1 = (4(1−δ)²/δ) E_π[s²; s ≤ d/2], A2 = n(d+1) E_π[s²; s > d/2], A3 = n(d+1)ν, A4 = the bound of Lemma T4,
A5 = E_π[i].
*Proof.* By Lemma T2 and Var(X) ≤ E[u²], Q ≤ 1 + E[u²] + ν − (j − E i)/(n(d+1)). Multiply (T) by
1/(n(d+1)) and use Lemma T3(d): Q ≤ 1 − ρ_n ≤ (1 − 1/n²)p(n−1)p(n+1)/p(n)², which is (ii). ∎

**Bounds for the π-moments.** Write Z = f(n)/C(n,d) = Σ_I e_ip(s) R(s,i) ≥ 1 (the term s = 0). For q ∈ (0,1),
y > 0 with (1 + y)q < 1 the series F(q, y) = Σ_{s,i} e_ip(s) q^s y^i = Π_k 1/(1 − (1 + ky)q^k) converges
(log(1 + ky) − k log(1/q) is concave in k and negative at k = 1), and its Boltzmann moments are explicit k-sums:
with ρ_k = (1+ky)q^k and τ_k = k y q^k,
E s = Σ kρ_k/(1−ρ_k), Var s = Σ k²ρ_k/(1−ρ_k)², E i = Σ τ_k/(1−ρ_k), Var i = Σ [τ_k/(1−ρ_k) + τ_k²/(1−ρ_k)²].

Fix a δ-interval [δ_a, δ_b] ⊂ [0, 1/2]. Then d ≥ d_min = max(301, ⌈5000 δ_a⌉), j ≥ 2500, n ≥ n_min =
max(5000, ⌈d_min/δ_b⌉). Let θ = 0.03.
 * Lower bound on Z (Lemma T3(c), δ^s(1−δ)^i ≥ δ_a^s(1−δ_b)^i; the bracket is negative for s > d):
   Z ≥ F(δ_a, 1−δ_b)·[1 − E_B s(s−1)/(2d_min) − E_B i(i−1)/5000], B the Boltzmann law at (δ_a, 1−δ_b).
 * Bulk s ≤ θn: y_s ≤ y⁺ = (1−δ_a)/(1−θ), so Σ_{s≤θn} s² e_ip(s) R / δ ≤ Σ s² e_ip(s) δ_b^{s−1} y⁺^i =
   F(δ_b, y⁺) E[s²]/δ_b (s ≥ 1 in the sum, δ^{s−1} ≤ δ_b^{s−1}).
 * Middle θn < s ≤ d/2 (s ≥ 150): y_s ≤ y_m = (1−δ_a)/(1−δ_b/2), Σ_i e_ip(s) y_m^i ≤ F(x, y_m) x^{−s} for any
   x ∈ (δ_b, 1/(1+y_m)), so the contribution is ≤ F(x, y_m) Σ_{s≥150} s² (δ_b/x)^s (divided by δ_b for A1).
 * Tail s > d/2: Lemma T3(b) with s(s−1)/(2d) ≥ (s−1)/4 and Σ_i e_ip(s) ≤ F(0.47, 1)·0.47^{−s} give, using
   n(d+1)δ^s = d(d+1)δ^{s−1},  A2 ≤ e^{(1−δ_a)/4} F(0.47,1) M(d_min)/(δ_b Z_low) with r = δ_b e^{−(1−δ_b)/4}/0.47 < 1
   and M(d) = d(d+1) r^{(d+1)/2}[(d+2)²/(4(1−r)) + (d+2)r/(1−r)² + r(1+r)/(1−r)³] ≥ d(d+1)Σ_{s>d/2} s² r^s;
   M is nonincreasing for d ≥ d_min because M(d+1)/M(d) ≤ √r (1 + 2/d)(1 + 1/d)² < 1 (checked).
 * ν: New ≤ [q^{d+1}]F(q,1) ≤ F(0.45,1)·0.45^{−d−1} and f(n) ≥ C(n,d) ≥ max((n/d)^d, e^{nH(δ)}/(n+1)),
   nH(δ) ≥ d H(δ_b)/δ_b (H(x)/x decreases); both resulting bounds decrease in d ≥ d_min (checked).
 * A5 ≤ [F(δ_b, y⁺) E[i] + (middle) + (tail)]/Z_low, using i ≤ s ≤ s² off the bulk.
 * The right side j = n(1−δ) ≥ n(1−δ_b), and n(1 − δ_b) − 0.6417 δ_b √n increases in n, so it suffices to check
   (T) at n = n_min with the n-independent bounds A1, A2, A3, A5.

**Proof of Theorem T.** r3_topT.py covers [0, 1/2] by 198 intervals ([0, 0.005], [0.005, 0.01], then width
0.0025) and verifies (T) on each with the bounds above, evaluated in 40-digit arithmetic with relative safety
margin 10⁻⁶ and a 10⁻⁵⁵ allowance for truncated k-sums (whose terms decay geometrically with ratio < 1/2 there).
All intervals pass; the largest ratio (left side of (T))/j is 0.136 (at δ ≈ 1/2, n = 5000: A1 = 311, A4 = 24,
A5 = 5.4, other terms < 10⁻¹⁸, against j = 2500). By Proposition T5, (ii) holds. ∎

## 3. Theorem C′

Round 2 Lemma 7 gives an explicit bound B_j(n) with (ii) at (j, n) whenever B_j(n) ≤ j − 1, every factor
nonincreasing in n ≥ 5001 (Lemma 8), and a majorant Bmaj(j) of B_j(n)/(j−1) valid for all n ≥ A j⁴ (with
ν = 1 + 1.4/j) that decreases in j (proof.md, Theorem C(b)); the derivation holds for any A with A·30⁴ ≥ 5001
(the only A-dependence is through √A and A in U, j W1 and e^{1/(Aj³)}).

*Proof of Theorem C′.* r3_fixedj.py uniform 300 1.6 30 14: for 14 ≤ j ≤ 29, B_j(max(5001, ⌈1.6 j⁴⌉)) ≤ (j−1)(1 − 10⁻⁶)
(largest ratio 0.99699, at j = 14); Bmaj(30) = 0.895 < 1, hence Bmaj(j) < 1 for all j ≥ 30. The per-j table is
r2_fixedj.py 40 300 (smallest n₀ on a 1% grid, refined, with B_j(n₀) ≤ (j−1)(1 − 10⁻⁶)). ∎

Failed: A = 1.5 or A = 1.0 uniformly from j = 14 (B_14(1.5·14⁴)/13 = 1.044).

## 4. Why the remaining range is hard (analysis; no proof)

 * Theorem T works because, for δ = d/n bounded away from 1, the e_j-weighted law of s = n − ℓ(λ) is O(1)
   (Boltzmann law of F at (δ, 1 − δ)), and each binomial component C(n − s − i, j − i) has curvature
   ≈ −(1−δ)/(δn), far larger than both Δ² log p(n) ≈ −0.64 n^{−3/2} and the variance loss. The same scheme
   extends in principle to δ ≤ δ₁ < 1 for n ≥ N(δ₁) (r3_Treach.log: Boltzmann ratio 0.07 at δ = 0.75, 0.42 at
   δ = 0.9, n = 5000), but the crude Chernoff bounds used here fail beyond δ ≈ 0.6 (the y-inflation y_s =
   j/(n − s) pushes (1 + y_s)δ ≥ 1 in the middle range), and the comparison with the Boltzmann law needs
   E s² ≪ d, i.e. j ≫ n^{3/4}. Heuristically (r3_Treach.log) the scheme cannot go below j ≈ 6–10 √n: the
   variance of the growth rates of the binomial components then cancels their curvature.
 * Theorem C works while the collision probability U(n) (proof.md Lemma 4) is small, i.e. j ≲ n^{1/4}.
 * In between, (ii) is a statement about a genuinely two-variable saddle point (q = e^{−τ/√n}, y = wτ/√n).
   The round-2 heuristic gives, for α = j/√n, a normalized margin n²·(log-margin of (ii))/(j−1) tending to
   −K(α)/(4α) ∈ [0.868, 1.117], and the exact data for n ≤ 4999 agree (minimum 0.908). Because the margin is of the same order
   as the main term once j ≳ √n, a proof there needs relative accuracy of only ≈ 10–50 % in Δ² log e_jp(n),
   but for n^{1/4} ≲ j ≪ √n it needs relative accuracy ≈ j/√n.

**GAP.** n ≥ 5000, 14 ≤ j ≤ n/2, n < n₀(j).

## 5. Evidence and replay

Python: python3 -I (mpmath).

| file | what | log |
|---|---|---|
| r3_topT.py | Theorem T certificate (198 δ-intervals) | r3_topT.log |
| r3_topT_check.py | exact checks: Lemma T1 for m ≤ 262; Lemma T2 identity and inequality, X ≥ 1, Lemma T3(a)(c),(d) at 10 pairs | r3_topT_check.log |
| r3_fixedj.py | copy of r2_fixedj.py with start index J0 for the uniform check | r3_fixedj_uniform.log |
| r2_fixedj.py 40 300 | n₀(j) for j ≤ 40 | r3_fixedj_40.log |
| r3_Treach.py | heuristic reach of the T scheme (not a proof) | r3_Treach.log |

Replay (each under 20 s):
```
PY=python3
$PY -I r3_topT.py; $PY -I r3_topT_check.py
$PY -I r3_fixedj.py uniform 300 1.6 30 14; $PY -I r2_fixedj.py 40 300
$PY -I r3_Treach.py
```
Round-2 replay (exact tables, Theorems B, C) is in proof.md Section 8.

## 6. Handoff

- **Goal.** Prove Conjecture 5(ii) (hence (i)) for all j ≥ 1, n ≥ 2.
- **Assumptions.** Rademacher's series for p(n) (cited, as in round 2). Floating-point evaluation (40–50 digits)
  of explicit closed-form bounds with relative margin 10⁻⁶; k-sums truncated where k³ρ_k < 10⁻⁶⁰ with a 10⁻⁵⁵
  allowance.
- **Result.** New: Theorem T, (ii) for n ≥ 5000 and 301 ≤ n − j ≤ (n−1)/2, so with Theorem B all j ≥ (n+1)/2;
  Theorem C′, (ii) for j ≥ 14 and n ≥ max(5001, 1.6 j⁴), with sharper n₀(j) for j ≤ 40. Remaining GAP:
  n ≥ 5000, 14 ≤ j ≤ n/2, n < n₀(j).
- **Failed attempts.** (1) Bounding Var(X) by E[(X−1)²] with |u| ≤ s·max(j, d+1)/… loses the cancellation
  between the s- and i-terms and fails for δ > 0.62 at n = 5000 (a signed bound in γs − i, γ = j/(d+1), keeps
  it). (2) Single Chernoff point for the middle s-range fails for δ ≳ 0.65. (3) The binomial mixture over ℓ(λ)
  (equivalently over the number of 1-parts) cannot reach j ≲ √n: variance of growth rates ≈ curvature.
  (4) Uniform Theorem C with A = 1.5 or 1.0 from j = 14.
- **Evidence.** This folder; files in Section 5.
- **Replay command.** Section 5.
- **Next test.** (a) Extend T to δ ≤ 3/4 at n ≥ 5000: signed quadratic bound E[(γs − i)²] (needs Cov(s, i)),
  Jensen lower bound for Z with the damping exp(−s²/(2d) − s³/(3d²)), and piecewise Chernoff on s-ranges with
  the exact falling-factorial integral ∫_0^σ log((δ − v)/(1 − v)) dv; the length constraint ℓ(μ) ≤ n − s only
  affects s > n/2 (tail) and the new terms at n + 1. (b) The middle n^{1/4} ≲ j ≲ 10√n: a rigorous two-variable
  saddle point for P(N = n | J = j) in the marked-partition Boltzmann model (unmarked part ⊥ marked part), with
  explicit Euler–Maclaurin remainders for Σ_k log(1 − (1 + ky)q^k) near (q, y) = (1, 0), aiming at relative
  error ≤ 0.3 in Δ² log e_jp(n) − Δ² log p(n) for α = j/√n ∈ [0.05, 10]; for α < 0.05 the mixture lemma of
  route (b) (gain E_π[ε_m] ≈ 1.5 j/n² against loss Var_π(φ_m) ≈ 0.5 j/n²) with the law of the marked mass.
