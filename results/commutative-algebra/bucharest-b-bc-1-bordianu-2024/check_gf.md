# Independent check of proof_gf.md (B-BC-1, Bordianu–Cimpoeaş Conjecture 3.7)

**Verdict: UPHELD.** No mathematical gap found. Each step was re-derived by hand. Each machine
step was re-run and also checked again by independent code. Four exposition points are
listed in §7. None of them changes the argument. Not peer reviewed.

Claim checked: for every n ≥ 2, with q = f(n) = ⌊(2n+1)/3⌋, β^q_k(I_n) ≥ 0 for all
0 ≤ k ≤ q. The criterion "hdepth ≥ q iff β^q_k ≥ 0 for all 0 ≤ k ≤ q" and the formula for
α_j were taken as given set-up. They were not re-checked.

## 1. Reduction and Lemma 1

* [u^{k−j}](1+u)^{−b} = (−1)^{k−j} C(b+k−j−1, k−j), and b+k−j−1 = q−j. So
  β^q_k = [u^k]((1+u)^n − I_n(u))(1+u)^{−b}, and [u^k](1+u)^{n−b} = C(m+k−1,k) because
  n − b = m+k−1. Correct. When m = 0 this term is δ_{k0}.
* Binet form: z² = z + u has roots 1+w and −w, and their difference is 1+2w. The cases n = 0
  and n = 1 give 1 and 1+w+w² = 1+u. Correct.
* Residue step: for φ(w) = w + w² (order 1), [u^k]H = res H(φ)φ′/φ^{k+1}
  = [w^k] H(φ(w))(1+2w)(1+w)^{−k−1}. This is the standard formal Lagrange substitution.
  The factor 1+2w cancels. The exponent is (1+w)^{n+2−k−1} = (1+w)^{m+b}, and
  (1+w)^{m+b}(1+w+w²)^{−b} = (1+w)^m R^b. The (−w)^{n+2} part starts in degree n+2 > k.
  Correct for every q ≤ n and k ≤ q.
* (1.1): R^b = Σ_s C(b+s−1,s)(−1)^s w^{2s}(1+w)^{−s}. Terms with s > m start in degree
  ≥ 2m+2. So the formula holds for k ≤ 2m+1. (1.2): (1+w)^m(1−w²)^{−m} = (1−w)^{−m}. Correct.
* **Exact test (independent route).** `check_gf_identities.py`, part 1. It covers all
  2 ≤ n ≤ 80, **all** 0 ≤ q ≤ n and all 0 ≤ k ≤ q, which is 91 877 triples. It checks
  β (from the definition with α_j) = C(m+k−1,k) − [u^k]I_n(u)(1+u)^{−b}. It checks that this
  u-side γ equals [w^k](1+w)^{m+b}(1+w+w²)^{−b}, built from 1/(1+w+w²) = (1−w)/(1−w³). That
  route is different from the one in gf_exact.py. It also checks (1.1) and (1.2) whenever
  k ≤ 2m+1. All pass. (gf_exact.py tests only n ≤ 70 and q ≥ ⌈n/2⌉.)

## 2. Range claim (0.1)

* n = 3r gives (m,q) = (r, 2r).
* n = 3r+1 gives (r, 2r+1).
* n = 3r+2 gives (r+1, 2r+1).

So b + k = q + 1 ≤ 2m + 2, with equality when n ≡ 1 (mod 3), and m = ⌈(n−1)/3⌉ ≥ 1.
Correct.

## 3. Case b ≤ m

Dropping the odd terms −T_s (each T_s ≥ 0) is valid. For s ≤ m:
C(b+s−1,s) ≤ C(m+s−1,s) because b ≤ m, and C(m−s,j) ≤ C(m,j). So T_s ≤ U_s, and summing
(1.2) gives the bound. Correct.

## 4. Case b > m, 2 ≤ k ≤ √m (3a)

* The ratio ρ_s = T_{s+1}/T_s is as stated (re-derived).
* The stated bound ρ_s ≤ (b+1)(k−2)(k−3)/((2m−k)(m−k+2)) is true, but its derivation is not
  written down. A derivation, for 1 ≤ s ≤ k/2 − 1 (the range where T_{s+1} ≠ 0):
  * (b+s)/(s+1) ≤ (b+1)/2, since b ≥ 1.
  * (k−2s)(k−2s−1) ≤ (k−2)(k−3).
  * s ↦ (m−s)(m−k+s+1) is a concave quadratic. Its two endpoint values differ by
    (k−2)(k−4)/4 ≥ 0, so its minimum on the range is (m−1)(m−k+2).
  * Hence ρ_s ≤ (b+1)(k−2)(k−3)/(2(m−1)(m−k+2)), and 2(m−1) ≥ 2m−k because k ≥ 2.
* With b+1 ≤ 2m+3−k, F and G are as stated.
  * G decreases on x ≤ m.
  * F′ = (2m+3−x)(2x−5) − (x−2)(x−3) ≥ (2m+3−√m) − m > 0 on [3, √m].
  * G − F at x = √m is 8x³−15x²+19x−18. Re-expanded by hand, it is 24 at x = 2 and its
    derivative 24x²−30x+19 > 0, so it is positive for x ≥ 2.
* So ρ_s ≤ 1 for s ≥ 1. The pairing −(T_1−T_2)−(T_3−T_4)−… ≤ 0 then gives
  γ ≤ T_0 = C(m,k) ≤ C(m+k−1,k). Correct.

## 5. Case b > m, k > √m, m ≥ 160 (3b)

* **β range.** b ≥ m+1 and b ≤ 2m+2−k ≤ 2m, so β ∈ (1,2] and k ≤ m+1. S_β is affine in β.
  The bounds used are independent of β, so checking β = 1 and β = 2 suffices.
* **P and Q.** |1+w|² and |1+w+w²|² were re-expanded by hand. They were also checked exactly
  at Pythagorean rational points in `check_gf_bernstein.py`. R has its poles on |w| = 1, and
  Q > 0 for r < 1. Then |F| = P^{(m+b)/2}Q^{−b/2} = (1−r)^{−m}e^{mS_β}. Correct.
* **Cauchy.** |γ_k| ≤ r^{−k}(2π)^{−1}∫|F| uses the mean, not the max. Correct.
* **Stirling (3.1).** C(m+k−1,k) = (m/(m+k))C(m+k,k). Robbins gives
  N! = √(2πN)(N/e)^N e^{ρ_N} with 1/(12N+1) < ρ_N < 1/(12N). Taking the lower bound for N!
  and the upper bounds for k! and m!, then dropping e^{1/(12N+1)} ≥ 1, gives exactly (3.1).
  The direction is correct (it is a lower bound on the binomial).
* **r ≤ 51/100.** r = k/(m+k) ≤ (m+1)/(2m+1) ≤ 51/100 for m ≥ 25. The proof's "m ≥ 49" is
  sufficient.
* **(A′).** On r ≤ 1/10 we have 1 − 3r² − r(1−c) ≥ 0.77 > 0. The certified polynomial
  inequality gives 2S_β ≤ log(1 − 3r² − r(1−c)) ≤ −3r² − r(1−c), using
  e^{−x} ≥ 1 − x, which is the correct direction.
  * 1 − cos θ = 2sin²(θ/2) ≥ 2θ²/π² on |θ| ≤ π. Extending the integral to ℝ gives
    √(π/(8X)) with X = mr/2.
  * Combined with (3.1): √(π/(4mr)) · √(2πmr)/(1−r) = (π/√2)/(1−r) ≤ (π/√2)(10/9). This
    matches the stated factor.
  * k > √m gives r > 1/(1+√m), so mr² > (1+m^{−1/2})^{−2}, and 1/(12k) < 1/(12√m). The
    bound decreases in m.
  * At m = 160, an interval-arithmetic check gives 3.6264604 > 2.4858775
    (`check_gf_constants_iv.py`).
* **(B′).** Q^β(1−2σ) ≥ P^{1+β}(1−r)² gives S_β ≤ ½log(1−2σ) ≤ −σ.
  * The ratio is e^{−mσ}√(2πmr/(1−r)²)e^{1/(12m)+1/(12k)}. It is increasing in r, so using
    r_{i+1} is valid, and e^{1/(12k)} ≤ e^{1/12}.
  * Worst case in m: h(m) = mσ − ½log m has h′ = σ − 1/(2m) ≥ 0 for m ≥ 1/(2σ_i). The
    largest value of 1/(2σ_i) is 29.4 < 160. The term 1/(12m) decreases. So m = 160 is the
    worst case. This monotonicity is proved, not assumed.
* **Interval arithmetic** (`check_gf_constants_iv.py`). It uses mpmath.iv with outward
  rounding and exact rational inputs, so the 50-digit floats in gf_constants.py are not
  needed. All nine margins at m = 160 are positive. The smallest is 0.1119188, on
  r ∈ [1/10, 3/25]. A negative control with M0 = 120 fails, as it should.
* **Bernstein certificates.** gf_certify.py was read line by line.
  * The polynomial is correct: 1 − 2C1r² − 2C2r(1−c) with C1 = 3/2 and C2 = 1/2.
  * For (A′), dividing by r is exact; the script asserts N(0,c) ≡ 0. The quotient is ≥ 0 and
    r ≥ 0, so N ≥ 0. At (r,c) = (0,1) the quotient equals 0, so the certificate is tight
    there. That is allowed: a Bernstein vertex coefficient equals the vertex value, and
    "≥ 0" is accepted.
  * The tensor Bernstein conversion formula is correct. All arithmetic is exact
    (sympy rationals and Fractions). The domains are the full c ∈ [−1,1]. The nine
    r-intervals are closed, contiguous, and cover [1/10, 51/100].
* **Independent re-certification** (`check_gf_bernstein.py`). It uses no sympy. Polynomials
  are built from Fraction dicts. Each box is first cut into a uniform 4×8 grid and then
  bisected if needed. The script checks that the accepted boxes tile the domain (by exact
  area). It also self-tests that corner coefficients equal corner values. All 20
  inequalities pass.
  * Negative control: σ = 0.0195 on [1/10, 3/25] correctly fails for β = 1. The value of
    −S_1 at (r,c) = (1/10,1) is ≈ 0.0191.
* **Coverage of 3b.** k ≤ √m goes to 3a. k > √m with r ≤ 1/10 goes to (A′).
  r ∈ [1/10, 51/100] goes to (B′). k = 0 and k = 1 hold with equality (γ_1 = m, since
  [w]R = 0). Complete.

## 6. Finite range

m(n) = ⌈(n−1)/3⌉ ≤ 159 holds exactly when n ≤ 478, and m(479) = 160. gf_exact.py loops over
2 ≤ n ≤ 478 with q = f(n) and all 0 ≤ k ≤ q. Its Horner loop computes
Σ_j α_j t^j(1−t)^{q−j}, whose t^k coefficient is β^q_k. No truncation occurs, because the
degree is ≤ j at step j. Re-run result: all values ≥ 0.

Independent re-run (`check_gf_identities.py`, part 2) uses the direct alternating sum. It
passes and reports max m = 159 on the range.

Extra check (part 3): the full Theorem, γ(m,b,k) ≤ C(m+k−1,k) for every b ≥ 1 and
b+k ≤ 2m+2, holds exactly for 1 ≤ m ≤ 200. This overlaps the analytic range 160–200 and
agrees with it.

## 7. Exposition points (no effect on validity)

1. §3a: the bound on ρ_s should carry its derivation (given in §4 above).
2. §3b: "m ≥ 49" can be "m ≥ 25". The text should say that (3.1) drops e^{1/(12(m+k)+1)}.
3. gf_constants.py uses floating point (50 digits). The margins are large, and the interval
   re-check makes this rigorous.
4. The t-form remark after Lemma 1 ("J_n(t)(1−t)^{−m} is a polynomial of degree ≤ q")
   needs q ≥ ⌈n/2⌉, which holds for q = f(n). It is not used in the proof.

## Replay

```
PY=python3
cd .
$PY gf_certify.py; $PY gf_constants.py; $PY gf_exact.py 478   # original: ALL CERTIFIED / M0 = 160 OK / pass
$PY check_gf_identities.py 478 200    # Lemma 1 all q<=n<=80; finite range; Theorem m<=200 (~8 s)
$PY check_gf_bernstein.py             # independent exact Bernstein: PASS (<1 s)
$PY check_gf_constants_iv.py          # interval arithmetic at M0=160: PASS
```
