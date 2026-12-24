# B-BC-1: proof of Conjecture 3.7 of Bordianu–Cimpoeaş (arXiv:2411.10844) by generating functions

**Claim.** Let I_n ⊂ S = K[x_1,…,x_n] be the edge ideal of the path P_n. Then for every n ≥ 2,
hdepth(I_n) ≥ f(n) := ⌊(2n+1)/3⌋.

**Status.** Complete proof. It has three parts: an exact algebraic reduction, an analytic bound
for m = n − f(n) ≥ 160, and an exact integer check for n ≤ 478, which covers every n with m < 160.
The analytic part needs two-variable polynomial inequalities. These are certified by an exact
rational Bernstein expansion (`gf_certify.py`). It also needs one-variable conditions on m
(`gf_constants.py`). Not peer reviewed; an independent internal check is in check_gf.md.

Quantifiers: for all n ≥ 2, with q = f(n), for all 0 ≤ k ≤ q, β^q_k(I_n) ≥ 0.

## 0. Set-up

α_j = C(n,j) − C(n−j+1,j) is the number of j-subsets of [n] that contain an edge. Also
β^q_k = Σ_{j≤k} (−1)^{k−j} C(q−j,k−j) α_j. Write

* m := n − q, b := q + 1 − k (so b ≥ 1 for k ≤ q, and n = m + b + k − 1),
* i_j = C(n+1−j, j) and I_n(u) = Σ_j i_j u^j (the independence polynomial of P_n),
* R(w) := (1+w)/(1+w+w²) = (1−w²)/(1−w³).

For q = f(n): n = 3r gives (m,q) = (r, 2r); n = 3r+1 gives (r, 2r+1); n = 3r+2 gives (r+1, 2r+1).
So m = ⌈(n−1)/3⌉ ≥ 1 and q ≤ 2m+1, that is,

  b + k = q + 1 ≤ 2m + 2.                                                          (0.1)

Since [u^k] u^j (1+u)^{−b} = (−1)^{k−j} C(b+k−j−1, k−j) = (−1)^{k−j} C(q−j, k−j), we get

  β^q_k = [u^k] ((1+u)^n − I_n(u)) (1+u)^{−b} = C(n−b, k) − [u^k] I_n(u)(1+u)^{−b}
        = C(m+k−1, k) − γ_k,   γ_k := [u^k] I_n(u)(1+u)^{−b}.

## 1. Closed form for γ (the bivariate generating function)

**Lemma 1.** For 0 ≤ k ≤ q, γ_k = [w^k] (1+w)^m R(w)^b.

*Proof.* Substitute u = w + w². Then 1 + u = 1 + w + w². The roots of z² = z + u are z = 1+w and
z = −w. The recursion I_n = I_{n−1} + u I_{n−2}, with I_0 = 1 and I_1 = 1+u, gives the Binet form
I_n(w+w²) = ((1+w)^{n+2} − (−w)^{n+2})/(1+2w). The formal residue change of variables for
u = w + w² (order one, du = (1+2w)dw) gives [u^k]H(u) = [w^k] H(w+w²)(1+2w)(1+w)^{−k−1}. Hence

  γ_k = [w^k] ((1+w)^{n+2} − (−w)^{n+2}) (1+w+w²)^{−b} (1+w)^{−k−1}.

The (−w)^{n+2} term has no w^k coefficient because k ≤ q < n+2. Also n+1−k = m+b. ∎

The equivalent t-form: with t = w(1+w)/(1+w+w²), 1−t = 1/(1+w+w²) and
J_n(t) := (1−t)^n I_n(t/(1−t)) = ((1+w)^{n+2} − (−w)^{n+2})/((1+2w)(1+w+w²)^n). Also
β^q_k = [t^k](1 − J_n(t))/(1−t)^m. This matches the recursion B_n = (1−t)B_{n−1} + t(1−t)B_{n−2}.
When q ≥ ⌈n/2⌉ (true for q = f(n)), J_n(t)(1−t)^{−m} is a polynomial of degree ≤ q, so hdepth(I_n) ≥ q exactly when the power series
(1−J_n(t))/(1−t)^m has nonnegative coefficients.

**Single-sum form.** R^{−1} = 1 + w²/(1+w). So, for k ≤ 2m+1 (the terms with s > m start in
degree ≥ 2m+2),

  γ_k = Σ_{s≥0} (−1)^s T_s,  T_s := C(b+s−1, s) C(m−s, k−2s),                       (1.1)

  C(m+k−1,k) = [w^k](1+w)^m (1−w²)^{−m} = Σ_{s≥0} U_s,  U_s := C(m+s−1,s) C(m, k−2s).     (1.2)

So the conjecture is equivalent to the following statement.

**Theorem.** For integers m ≥ 1, b ≥ 1, k ≥ 0 with b + k ≤ 2m+2:
  γ(m,b,k) := [w^k](1+w)^m R(w)^b ≤ C(m+k−1, k).

(The cases k = 0, 1 hold with equality: γ_0 = 1 and γ_1 = m.)

## 2. Case b ≤ m (all m)

From (1.1), drop the odd (negative) terms: γ ≤ Σ_{s even} T_s. For b ≤ m and s ≤ m,
C(b+s−1,s) ≤ C(m+s−1,s) and C(m−s, j) ≤ C(m, j). So T_s ≤ U_s, and by (1.2)
γ ≤ Σ_s U_s = C(m+k−1,k). ∎

## 3. Case b ≥ m+1, 2 ≤ k (so k ≤ m+1 and 1 < b/m ≤ 2)

### 3a. Regime II: 2 ≤ k ≤ √m (all m ≥ 4)

T_{s+1}/T_s = ρ_s = (b+s)(k−2s)(k−2s−1) / ((s+1)(m−s)(m−k+s+1)). For s ≥ 1 with T_{s+1} ≠ 0:

  ρ_s ≤ (b+1)(k−2)(k−3) / ((2m−k)(m−k+2)) ≤ F(k)/G(k).

The first inequality uses four facts, valid for 1 ≤ s ≤ k/2 − 1 (where T_{s+1} ≠ 0):
(b+s)/(s+1) ≤ (b+1)/2 since b ≥ 1; (k−2s)(k−2s−1) ≤ (k−2)(k−3); m − s ≥ m − k/2; and
m − k + s + 1 ≥ m − k + 2. So the denominator (s+1)(m−s)(m−k+s+1) is at least
(s+1)·(2m−k)/2·(m−k+2), and (b+s)/(s+1) ≤ (b+1)/2 then gives the bound. The second inequality
uses b + 1 ≤ 2m + 3 − k (from b ≤ 2m+2−k), with

  F(x) = (2m+3−x)(x−2)(x−3),  G(x) = (2m−x)(m−x+2).

G decreases for x ≤ m. F increases on [3, √m], because
(2m+3−x)(2x−5) ≥ m ≥ (x−2)(x−3) there. With x = √m we get
G(x) − F(x) = 8x³ − 15x² + 19x − 18 > 0 for x ≥ 2. So for 3 ≤ k ≤ √m we have
F(k) ≤ F(√m) ≤ G(√m) ≤ G(k), and F(2) = 0. Hence (T_s)_{s≥1} is nonincreasing. The tail
Σ_{s≥1}(−1)^s T_s = −(T_1−T_2) − (T_3−T_4) − … is then ≤ 0. So γ ≤ T_0 = C(m,k) ≤ C(m+k−1,k). ∎

### 3b. Cauchy bounds (m ≥ M0 = 160, k > √m)

R is analytic in |w| < 1. For 0 < r < 1, |γ_k| ≤ r^{−k} (2π)^{−1} ∫ |F(re^{iθ})| dθ, where
F = (1+w)^m R^b. With c = cos θ, P = |1+w|² = 1 + r² + 2rc and
Q = |1+w+w²|² = 1 − r² + r⁴ + 2r(1+r²)c + 4r²c², we have |F| = (1−r)^{−m} exp(m S_β(r,c)), where

  S_β = ½(1+β) log P − ½β log Q + log(1−r),  β = b/m ∈ (1, 2].

S_β is linear in β, so a bound proved at β = 1 and at β = 2 holds for all β in [1, 2]. Take
r = k/(m+k). Robbins' Stirling bounds give (dropping the factor e^{1/(12(m+k)+1)} ≥ 1)

  C(m+k−1,k) ≥ r^{−k}(1−r)^{−m} √(m/(2πk(m+k))) e^{−1/(12m)−1/(12k)}.                 (3.1)

For k ≤ m+1 and m ≥ 25, r ≤ (m+1)/(2m+1) ≤ 51/100.

**(A′), certified.** For β ∈ {1,2}, 0 ≤ r ≤ 1/10 and −1 ≤ c ≤ 1:
Q^β(1 − 3r² − r(1−c)) − P^{1+β}(1−r)² ≥ 0.
Since e^{−x} ≥ 1−x, this gives S_β ≤ −(3/2)r² − (1/2)r(1−c). Using 1 − cos θ ≥ 2θ²/π² gives
(2π)^{−1}∫e^{−X(1−cosθ)}dθ ≤ √(π/(8X)). Hence, for r ≤ 1/10,

  |γ_k| / C(m+k−1,k) ≤ e^{−(3/2) m r²} · (π/(2√(1/2))) · (10/9) · e^{1/(12m)+1/(12k)}.

For k > √m we have m r² ≥ (1+m^{−1/2})^{−2}. At m = 160 the right side is 2.486/3.627 < 1, and it
decreases in m.

**(B′), certified.** For β ∈ {1,2} and r ∈ [r_i, r_{i+1}] (nine intervals covering
[1/10, 51/100], with margins σ_i ∈ {0.017, 0.023, 0.035, 0.062, 0.095, 0.11, 0.12, 0.11, 0.09};
see `INTERVALS` in gf_certify.py): Q^β(1−2σ_i) − P^{1+β}(1−r)² ≥ 0. So S_β ≤ −σ_i, and with (3.1)

  |γ_k| / C(m+k−1,k) ≤ e^{−mσ_i} √(2π m r_{i+1}/(1−r_{i+1})²) e^{1/(12m)+1/12} < 1

for m ≥ 160. The smallest log-margin is 0.112, on the first interval. mσ − ½log m increases
for m ≥ 1/(2σ_i).

The three regimes cover every k ≥ 2: k ≤ √m (3a); k > √m with r ≤ 1/10 (A′); r > 1/10 (B′).
So the Theorem holds for all m ≥ 160.

## 4. Finite part (m ≤ 159)

m(n) ≤ 159 holds exactly when n ≤ 478. `gf_exact.py` computes β^{f(n)}_k(I_n) exactly (Python
integers) for 2 ≤ n ≤ 478 and 0 ≤ k ≤ f(n). All values are ≥ 0. The script also checks
Lemma 1 and (1.1) against the definition for n ≤ 70 and every q in [⌈n/2⌉, n−1].

## Replay

```
PY=python3
cd state/jobs/bucharest-unsolved/solve/B-BC-1
$PY gf_certify.py      # (A'), (B') Bernstein certificates, exact rationals: "ALL CERTIFIED"
$PY gf_constants.py    # one-variable conditions at M0 = 160: "M0 = 160 OK"
$PY gf_exact.py 478    # identities + finite range n <= 478
```

## Remarks

* Sections 2–3 prove more than the claim when m ≥ 160: γ ≤ C(m+k−1,k) whenever b + k ≤ 2m+2.
  So β^q_k(I_n) ≥ 0 for every q ≤ 2m+1 with m = n − q ≥ 160. The finite check covers only
  q = f(n). This is consistent with hdepth(I_n) ≈ 0.78n found numerically.
* Points to read critically: the residue change of variables (Lemma 1, formal and standard);
  the use of e^{−x} ≥ 1−x to turn (A′) and (B′) into polynomial statements; and Bernstein
  nonnegativity, where all coefficients ≥ 0 on a box implies the polynomial is ≥ 0 there. For
  (A′) the polynomial is divided by the exact factor r first.
