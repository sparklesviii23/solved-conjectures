# LOGIC_PHYSICS-23: proof of Conjecture 1 of arXiv 1511.05274 (Q ≡ 0, T(1/2))

Status: **PROVED** (complete proof below, no gaps). Not peer reviewed.md: all lemmas and the theorem upheld; one remark reworded).

Source: I. Popescu, *Free Functional Inequalities on the Circle*, arXiv:1511.05274v3 (2017),
Definition 3 (7.1), Definition 4 (8.1), Proposition 6, Conjecture 1 (local copy `source paper 1511.05274.txt`).

## 1. Definitions (as in the source)

* T is the unit circle, α the Haar (uniform) probability measure, exp(x) = e^{ix}.
* Lift of a measure μ on T: μ̄(A) = Σ_{n∈Z} μ(exp(A ∩ [2nπ, 2(n+1)π))); μ̄_u is the restriction of μ̄ to
  [u, u+2π) (a probability measure on R).
* (7.1) W̃_p(μ,ν) = sup { W_p(μ̄_u, ν̄_v) : u, v ∈ [0,2π], ∫ x μ̄_u(dx) = ∫ x ν̄_v(dx) }, where W_p on
  the right is the usual Wasserstein distance on R (sup of the empty set = +∞).
* E_Q(μ) = ∫ Q dμ − ∬ log|z − w| μ(dz) μ(dw); μ_Q its minimiser. For Q ≡ 0, μ_Q = α and E_0(α) = 0
  (Lemma 1 below), so E_Q(μ) − E_Q(μ_Q) = E(μ) := −∬ log|z − w| dμ dμ ∈ (−∞, +∞]
  (the kernel is ≥ −log 2, so the integral is well defined).
* (8.1) T(ρ): ρ W̃_2²(μ, μ_Q) ≤ E_Q(μ) − E_Q(μ_Q) for every (smooth) probability measure μ on T.
* Fourier coefficients: μ̂(n) = ∫_T z^{−n} μ(dz).

**Conjecture 1.** For Q ≡ 0, T(1/2) holds: (1/2) W̃_2²(μ, α) ≤ E(μ) for all μ.

## 2. Result

**Theorem.** For every Borel probability measure μ on T (smooth or not, atoms allowed),

  E(μ) − (1/2) W̃_2²(μ, α) = Σ_{n≥2} (1 − 1/n) |μ̂(n)|² / n  ≥ 0     (in [0, +∞]).

Hence T(1/2) holds for Q ≡ 0 (Conjecture 1 is true). The constant 1/2 is sharp: equality holds iff
μ̂(n) = 0 for all n ≥ 2, i.e. iff dμ = (1 + a cos(x − x0)) dx/(2π) with 0 ≤ a ≤ 1; for a > 0 these
measures violate T(ρ) for every ρ > 1/2.

The proof uses three exact formulas:
E(μ) = Σ_{n≥1} |μ̂(n)|²/n (Lemma 1), W̃_2²(μ,α) = Var H (Lemma 2), Var H = 2 Σ_{n≥1} |μ̂(n)|²/n² (Lemmas 3, 4).

## 3. Notation

F(x) := μ̄([0,x]) for x ≥ 0 and F(x) := −μ̄((x,0)) for x < 0. F is nondecreasing, right-continuous,
F(x + 2π) = F(x) + 1. Quantile Q(s) := inf{x : F(x) ≥ s}, s ∈ R: nondecreasing, Q(s + 1) = Q(s) + 2π.
H(s) := Q(s) − 2πs (1-periodic, bounded); Var H := ∫_0^1 H² ds − (∫_0^1 H ds)².
φ(x) := x − 2πF(x) (2π-periodic, bounded, Borel); φ̂(n) := (1/2π) ∫_0^{2π} e^{−inx} φ(x) dx.

## 4. Lemmas and proofs

**Lemma 1 (energy).** E(μ) = Σ_{n≥1} |μ̂(n)|²/n in [0, +∞]. In particular E ≥ 0 = E(α).

*Proof.* Let k(θ) = −log|1 − e^{iθ}| (k(0) = +∞) and, for 0 < r < 1, k_r(θ) = −log|1 − re^{iθ}|
= Σ_{n≥1} r^n cos(nθ)/n, the series converging absolutely and uniformly in θ. By Fubini,
∬ k_r(x − y) dμ̄_0(x) dμ̄_0(y) = Σ_{n≥1} r^n |μ̂(n)|²/n. Bounds: |1 − re^{iθ}| ≤ 2 gives k_r ≥ −log 2, and
|1 − re^{iθ}|² = (1−r)² + 4r sin²(θ/2) ≥ r |1 − e^{iθ}|² gives k_r ≤ k + (1/2) log(1/r) ≤ k + log 2 for
r ≥ 1/2. Also k_r → k pointwise (including θ = 0). If ∬ k dμ dμ < ∞, then |k| is integrable (k ≥ −log 2)
and dominated convergence applies; if it is +∞, Fatou applied to k_r + log 2 ≥ 0 gives ∞ on the left.
On the right, Σ r^n a_n ↑ Σ a_n as r ↑ 1 for a_n = |μ̂(n)|²/n ≥ 0 (monotone convergence). Since
|z − w| = |1 − e^{i(x−y)}| for z = e^{ix}, w = e^{iy}, the two limits give the claim. For μ = α all μ̂(n) = 0. ∎

**Lemma 2 (W̃ to the uniform measure).** For every probability μ on T, W̃_2²(μ, α) = Var H < ∞.

*Proof.* (i) Quantiles of the lifts. Fix u and put c = F(u−) (left limit). The distribution function of
μ̄_u is F_u(x) = F(x) − c on [u, u+2π), and F(x) − c ≤ 0 for x < u. Hence its quantile function is
Q_u(s) = inf{x : F(x) ≥ s + c} = Q(s + c) for s ∈ (0,1) (the infimum is < u + 2π because
F((u+2π)−) = c + 1 > s + c). The quantile function of ᾱ_v is v + 2πs.
(ii) Every admissible pair gives Var H. By the one-dimensional quantile formula,
W_2²(μ̄_u, ᾱ_v) = ∫_0^1 (Q(s + c) − v − 2πs)² ds = ∫_0^1 D(s)² ds with D(s) = H(s + c) + 2πc − v.
The constraint ∫ x μ̄_u(dx) = ∫ x ᾱ_v(dx) reads ∫_0^1 Q_u ds = v + π, i.e. ∫_0^1 D ds = 0. Hence
W_2² = Var_s D = Var_s H(s + c) = Var H, because H is 1-periodic.
(iii) Admissible pairs exist. Let M(c) = ∫_c^{c+1} Q(s) ds; M is continuous and M′(c) = Q(c+1) − Q(c) = 2π
wherever Q is continuous at c and c+1, so M(c) = M(0) + 2πc (M is Lipschitz). With u = 0 (c = 0) and
u = 2π (c = F(2π−) = 1) the mean of μ̄_u is M(0) ∈ [0, 2π), respectively M(0) + 2π; the matching v is
M(0) − π, respectively M(0) + π. One of these lies in [0, 2π]: if M(0) ≥ π take u = 0, otherwise u = 2π.
So the set in (7.1) is nonempty and every element equals Var H; the supremum is Var H. ∎

(Check: μ = δ_a gives Var H = π²/3, the value of Proposition 5(5) for p = 2.)

**Lemma 3 (Fourier coefficients).** For n ≠ 0, μ̂(n) = −in φ̂(n).

*Proof.* Fix a ∈ R. Integration by parts for the Lebesgue–Stieltjes integral (e^{−inx} is C¹):
μ̂(n) = ∫_{(a,a+2π]} e^{−inx} dF(x) = e^{−ina}(F(a+2π) − F(a)) + in ∫_a^{a+2π} e^{−inx} F(x) dx
= e^{−ina} + in ∫_a^{a+2π} e^{−inx} F dx. Also ∫_a^{a+2π} x e^{−inx} dx = 2πi e^{−ina}/n, so
φ̂(n) = i e^{−ina}/n − ∫_a^{a+2π} e^{−inx} F dx, and −in φ̂(n) = e^{−ina} + in ∫ e^{−inx} F dx = μ̂(n). ∎

**Lemma 4 (variance identity).** ∫_0^1 H ds = φ̂(0) and ∫_0^1 H² ds = (1/2π) ∫_0^{2π} φ² dx. Hence
Var H = Σ_{n≠0} |φ̂(n)|² = 2 Σ_{n≥1} |μ̂(n)|²/n².

*Proof.* Let Γ = {(x, s) ∈ R² : F(x−) ≤ s ≤ F(x)} be the completed graph of F (equivalently of Q). The map
(x, s) ↦ τ = x/(2π) + s is a bijection from Γ onto R (Γ is a maximal monotone relation and τ is strictly
increasing along it). Write its inverse as τ ↦ (x(τ), s(τ)). Both coordinates are nondecreasing and
x/(2π) + s = τ, so x/(2π) and s are 1-Lipschitz; x(τ+2) = x(τ) + 2π, s(τ+2) = s(τ) + 1. Put
w(τ) = x(τ) − 2πs(τ): Lipschitz and 2-periodic.
Except for countably many values of s (the jumps of Q), the point of Γ at height s is (Q(s), s), so
w = H(s) there; except for countably many x (the atoms of μ), the point of Γ at abscissa x is (x, F(x)),
so w = φ(x) there. For an absolutely continuous nondecreasing s(τ) and a countable set N, s′ = 0 a.e. on
s^{−1}(N); so the change-of-variables formula gives, for k = 1, 2 and any τ0,
∫_0^1 H(s)^k ds = ∫_{τ0}^{τ0+2} w^k s′ dτ and (1/2π) ∫_0^{2π} φ(x)^k dx = ∫_{τ0}^{τ0+2} w^k x′/(2π) dτ
(choose τ0 with s(τ0) = 0; then x runs over an interval of length 2π, and φ is 2π-periodic).
The difference is ∫ w^k (s′ − x′/2π) dτ = −(1/2π) ∫_{τ0}^{τ0+2} w^k w′ dτ = −[w^{k+1}]/(2π(k+1)) = 0 by
periodicity of w. Parseval for the bounded function φ gives (1/2π)∫φ² − φ̂(0)² = Σ_{n≠0} |φ̂(n)|², φ real gives
|φ̂(−n)| = |φ̂(n)|, and Lemma 3 gives |φ̂(n)|² = |μ̂(n)|²/n². ∎

**Proof of the Theorem.** By Lemmas 2 and 4, (1/2) W̃_2²(μ, α) = Σ_{n≥1} |μ̂(n)|²/n² (finite). By Lemma 1,
E(μ) = Σ_{n≥1} |μ̂(n)|²/n. Subtracting, E − W̃²/2 = Σ_{n≥1} (1/n − 1/n²)|μ̂(n)|², whose n = 1 term is 0 and
whose other terms are ≥ 0. Equality forces μ̂(n) = 0 for n ≥ 2, so dμ = (1 + 2 Re(μ̂(1) e^{ix})) dx/(2π)
(a measure with these coefficients is this one); positivity gives a = 2|μ̂(1)| ≤ 1. For such μ with a > 0,
W̃² = a²/2 > 0 and E = a²/4 = (1/2) W̃², so ρ W̃² > E for ρ > 1/2. ∎

**Remarks.** (1) Since W_2 ≤ W̃_2 (Proposition 5(2)), T(1/2) also holds with the usual circle
Wasserstein distance; for atomless μ the two agree for ν = α (Proposition 5(9)); the result does not use this. (2) Lemmas 2–4 say
W̃_2²(μ, α) = 4π² Var_{dx/2π}(F(x) − x/2π): an L² discrepancy of the distribution function.
(3) The source parametrises the transport by the uniform side, x ↦ θ(x), where E is a nonlinear functional
of ψ = θ − id and the pointwise bound (8.4) with h = 1/sin² fails. In the target variable the transport
displacement is φ, E(μ) is the H^{1/2} seminorm Σ_{n≥1} n|φ̂(n)|² exactly, W̃² is 2Σ_{n≥1}|φ̂(n)|² exactly,
and T(1/2) reduces to the spectral gap n ≥ 1 of the operator N, the step the source uses on the other side.

## 5. Evidence and replay

* `r2_verify.py` (log `r2_verify.log`, < 2 s):
  A. 12 piecewise-constant densities (sparse arcs, near-atoms, random): exact Var H from quantiles vs
  2Σ|μ̂|²/n² — max difference 6e−15 (tail bound ≤ 3e−14); E − W̃²/2 matches Σ(n−1)|μ̂|²/n² to 7 digits;
  min E/W̃² = 0.5808.
  B. 6 measures with atoms: Var H vs 2Σ|μ̂|²/n², differences ≤ 1.0e−6 = Fourier tail bound 2/N.
  C. Smooth densities: E by direct log-kernel quadrature equals the Fourier sum to 9 digits; Var H from
  numerical quantiles equals 2Σ|μ̂|²/n² to 8 digits; 2πf = 1 + 0.9 cos x gives E/W̃² = 0.500000.
* Earlier runs (`tfam.py`, `t12.c`, `trig.c`) found min E/W̃² ≈ 0.500001, consistent with the Theorem.

Replay: `cd solve/LOGIC_PHYSICS-23 && python3 -I r2_verify.py`

## 6. Handoff

* Goal: Conjecture 1 of arXiv 1511.05274 — for Q ≡ 0, (1/2) W̃_2²(μ, α) ≤ E(μ) for all μ on T.
* Assumptions: definitions exactly as in Section 1 (W̃ from (7.1) with u, v ∈ [0,2π]; E with |z − w| on the
  unit circle; E(α) = 0). Quantifier: all Borel probability measures μ (the source asks only smooth μ).
* Result: proved, with the exact identity E − W̃²/2 = Σ_{n≥2}(1 − 1/n)|μ̂(n)|²/n; sharp constant;
  equality iff 2πf = 1 + a cos(x − x0), 0 ≤ a ≤ 1.
* Failed attempt: the displacement-convexity route along x ↦ x + tψ(x) (source's approach) needs
  E″(t) ≥ Var ψ for the interpolants; not needed after the change to the target variable, not pursued.
* Evidence: `r2_verify.py`, `r2_verify.log`, plus round-1 files in this folder.
* Replay command: above.
* Next test: an independent read of Lemmas 2 and 4 (the only places where atoms and gaps in the support need
  care). Follow-up question: free HWI(1/2) for Q ≡ 0 via E = Σ n|φ̂(n)|² (Conjecture 2, LSI(1/2), is
  recorded as failing in LOGIC_PHYSICS-24, so it is not a target).
