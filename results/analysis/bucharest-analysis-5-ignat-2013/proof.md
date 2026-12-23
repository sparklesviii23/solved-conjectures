# ANALYSIS-5: the L^∞ decay for the nonlocal convection–diffusion system (arXiv:1301.6019)

Source: L. I. Ignat, T. I. Ignat, D. Stancu-Dumitru, *A compactness tool for the analysis of nonlocal
evolution equations*, arXiv:1301.6019v3, Section 1, lines 92–153 of `papers/1301.6019.txt`.

The equation is

    u_t = J*u − u + G*f(u) − f(u),   f(u) = |u|^{q−1}u,   x ∈ R^d, t > 0,   u(0) = φ ∈ L^1 ∩ L^∞.      (1.1)

The paper recalls from [14] (Ignat–Rossi, JFA 251 (2007)) the decay

    ‖u(t)‖_p ≤ C(p, d, ‖φ‖_1, ‖φ‖_∞) (t+1)^{−(d/2)(1−1/p)},   1 ≤ p < ∞.                           (1.5)

The paper then states: "As far as the authors know, the case p = ∞ in (1.5) is open." The paper's range
of q is **q > 1** (line 125: well-posedness "for any q > 1"). [14] treats the same q > 1.

**Status: SOLVED (positive answer).** The p = ∞ case holds for every q ≥ 1, every d ≥ 1 and all data in
L^1 ∩ L^∞. The proof needs fewer hypotheses than the paper. No moment condition (H1) on J or G is used,
and G may be any nonnegative function of mass at most one. The constant does not depend on q or on G.
The proof is self-contained: it does not use (1.5), and it reproves (1.5) with a constant that is
uniform in p.

---

## 1. Statement

**Hypotheses.**
* (J) J ∈ L^1(R^d), J ≥ 0, ∫J = 1, J(−z) = J(z), and J > 0 a.e. on some ball B_η(0), η > 0.
  These are (H0), (H2) and (H3) of the paper. The second moment in (H1) is **not** needed.
* (G) G ∈ L^1(R^d), G ≥ 0, ∫G ≤ 1. The first moment in (H1) is **not** needed, and neither is symmetry.
* q ≥ 1 and φ ∈ L^1 ∩ L^∞.

**Theorem.** Under (J) and (G), (1.1) has a unique global solution u ∈ C^1([0,∞); L^1 ∩ L^∞). For
every t ≥ 0:

    ‖u(t)‖_∞ ≤ C (1+t)^{−d/2},   with C = C(d, J, ‖φ‖_1, ‖φ‖_∞).

The constant C does not depend on q or G. Interpolating with ‖u(t)‖_1 ≤ ‖φ‖_1 gives, uniformly in
p ∈ [1, ∞]:

    ‖u(t)‖_p ≤ ‖φ‖_1^{1/p} C^{1−1/p} (1+t)^{−(d/2)(1−1/p)}.

**Quantifiers.** ∀ d ≥ 1, ∀ J satisfying (J), ∀ G satisfying (G), ∀ q ≥ 1, ∀ φ ∈ L^1 ∩ L^∞,
∃ C = C(d, J, ‖φ‖_1, ‖φ‖_∞) such that ∀ t ≥ 0, ‖u(t)‖_∞ ≤ C(1+t)^{−d/2}. C is explicit; see §5.

**Sharpness of the rate.** Suppose φ ≥ 0, φ ≢ 0 and q ≥ 1 + 1/d. Theorem 1.2 of the paper with p = 2
gives ‖u(t)‖_2 ≈ t^{−d/4}‖f_m‖_2. Since ‖u‖_∞ ≥ ‖u‖_2²/‖u‖_1, we get ‖u(t)‖_∞ ≳ t^{−d/2}, so the rate
is optimal there. In the subcritical range the true decay is expected to be faster. This is not needed
and not claimed.

---

## 2. Well-posedness and the L^r dissipativity of the nonlinear term

Let X = L^1 ∩ L^∞ with norm ‖·‖_1 + ‖·‖_∞, and define F(u) = J*u − u + G*f(u) − f(u).
* Convolution with J or G is bounded on X with norm ≤ 1.
* For ‖u‖_∞, ‖w‖_∞ ≤ R, |f(u) − f(w)| ≤ qR^{q−1}|u − w| pointwise. So f is Lipschitz on bounded sets
  of X.

So F is locally Lipschitz on X. Picard's theorem gives a unique maximal solution
u ∈ C^1([0, T_max); X). If T_max < ∞, then ‖u(t)‖_X → ∞. The a priori bound in Corollary 2 rules this
out, so T_max = ∞. This is the standard argument the paper alludes to on line 134.

For r > 1 write g_r(s) = |s|^{r−2}s. On X the functional w ↦ ∫|w|^r is Fréchet differentiable with
derivative h ↦ r∫g_r(w)h. Hence Φ_r(t) := ‖u(t)‖_r^r is C^1, and

    Φ_r'(t) = r∫ g_r(u)(J*u − u) dx + r∫ g_r(u)(G*f(u) − f(u)) dx.                                  (2.1)

**Lemma 1 (the nonlinear term dissipates every L^r norm).** For r > 1, q > 0 and u ∈ X:

    ∫ g_r(u) (G*f(u) − f(u)) dx ≤ 0.

*Proof.* Set a = |u(x)| and b = |u(y)|. Then |g_r(u(x)) f(u(y))| = a^{r−1}b^q. Young's inequality with
the conjugate exponents (r−1+q)/(r−1) and (r−1+q)/q gives

    a^{r−1}b^q ≤ ((r−1)/(r−1+q)) a^{r−1+q} + (q/(r−1+q)) b^{r−1+q}.

Integrate against G(x−y) dx dy. Each marginal of G(x−y) has mass ∫G ≤ 1, so

    ∫∫ G(x−y) g_r(u(x)) f(u(y)) dy dx ≤ ∫|u|^{r−1+q} = ∫ g_r(u) f(u).  ∎

**Lemma 2 (linear part).** For r > 1 and u ∈ X:

    r∫ g_r(u)(J*u − u) ≤ r∫|u|^{r−1}(J*|u|) − r‖u‖_r^r ≤ 0.

*Proof.* The first inequality is pointwise: g_r(u)·(J*u) ≤ |u|^{r−1}J*|u|. The second follows from
Hölder's inequality and ‖J*|u|‖_r ≤ ‖u‖_r. ∎

**Corollary 2.** t ↦ ‖u(t)‖_r is nonincreasing for every r ∈ [1, ∞]. The cases r ∈ (1, ∞) follow from
(2.1) and Lemmas 1–2. The cases r = 1 and r = ∞ follow by letting r → 1 or r → ∞ (u(t) ∈ X). In
particular ‖u(t)‖_1 ≤ ‖φ‖_1 and ‖u(t)‖_∞ ≤ ‖φ‖_∞, which recovers the bounds the paper states. Also
‖u(t)‖_r ≤ ‖φ‖_r ≤ M̃ := max{1, ‖φ‖_1, ‖φ‖_∞} for all r and t.

(Mass conservation ∫u(t) = ∫φ holds when ∫G = 1. It is not used.)

---

## 3. "Phase A": L^s → L^r propagation with constant → 1

**Splitting of J.** Fix K ≥ 1 with ε := ∫_{J>K} J ≤ 1/2. Put J_s = J·1{J>K} and J_b = J − J_s. Then
‖J_s‖_1 = ε, ‖J_b‖_1 = c := 1 − ε ∈ [1/2, 1] and ‖J_b‖_∞ ≤ K. If J is bounded, J_s = 0. This
splitting needs no compact support and no nondegeneracy.

**Lemma 3.** Let 1 ≤ s ≤ r ≤ ∞, r ≥ 2, and θ := 1/s − 1/r ∈ [0, 1]. Then for 0 ≤ t_0 ≤ t:

    ‖u(t)‖_r ≤ e^{−c(t−t_0)}‖u(t_0)‖_r + c^{1−θ}K^θ ∫_{t_0}^t e^{−c(t−σ)} ‖u(σ)‖_s dσ
             ≤ e^{−c(t−t_0)}‖u(t_0)‖_r + (K/c)^θ sup_{σ∈[t_0,t]} ‖u(σ)‖_s.

*Proof.* First take r < ∞ and write Φ = Φ_r. Apply (2.1), Lemma 1, the first inequality of Lemma 2,
and J*|u| = J_s*|u| + J_b*|u|. Hölder's inequality and Young's inequality then give

    Φ' ≤ −rΦ + rΦ^{1−1/r}(ε‖u‖_r + ‖J_b*|u|‖_r) = −rcΦ + rΦ^{1−1/r}β,
    β(t) := ‖J_b*|u(t)|‖_r ≤ ‖J_b‖_ρ‖u(t)‖_s,   1/ρ = 1 − θ.

Interpolation gives ‖J_b‖_ρ ≤ ‖J_b‖_1^{1−θ}‖J_b‖_∞^θ ≤ c^{1−θ}K^θ.

For η > 0 put Y_η = (Φ + η)^{1/r}. Then

    Y_η' = (1/r)(Φ+η)^{1/r−1}Φ' ≤ −cY_η + cη^{1/r} + β.

Gronwall's inequality followed by η → 0 gives the claim.

For r = ∞, fix s and let r → ∞. Then ‖u(t)‖_r → ‖u(t)‖_∞ for u(t) ∈ X, and the constants converge. ∎

So the constant (K/c)^θ → 1 as θ → 0. The pure-decay ("spike") part e^{−ct} of the dynamics is
handled here with no Stroock–Varopoulos loss.

---

## 4. "Phase B": nonlocal Nash inequality and the energy inequality

**Lemma 4 (symbol).** Ĵ is real, and for all ξ:

    1 − Ĵ(ξ) ≥ c_J min{|ξ|², 1}   for some c_J > 0.

*Proof.* We have 1 − Ĵ(ξ) = ∫J(z)(1 − cos ξ·z) dz. Let η' = min(η, π).

For |ξ| ≤ 1 and |z| ≤ η' we have |ξ·z| ≤ π, and 1 − cos s = 2sin²(s/2) ≥ 2s²/π². Hence

    1 − Ĵ(ξ) ≥ (2/π²) λ|ξ|²,   λ := min_{|e|=1} ∫_{B_{η'}} J(z)(e·z)² dz.

λ is the minimum of a continuous function on the unit sphere. It is positive because J > 0 a.e. on
B_{η'} and hyperplanes are null.

For |ξ| ≥ 1: 1 − Ĵ is continuous. It is positive, because J(1 − cos ξ·z) > 0 a.e. on B_{η'}. It tends
to 1 at ∞ by the Riemann–Lebesgue lemma. So its infimum δ over |ξ| ≥ 1 is positive. Take
c_J = min(2λ/π², δ). ∎

**Lemma 5 (nonlocal Nash).** Put E(v) := ½∫∫J(x−y)(v(x)−v(y))² dx dy = (2π)^{−d}∫(1−Ĵ)|v̂|².
For v ∈ L^1 ∩ L^2 and 0 < r ≤ 1:

    ‖v‖_2² ≤ C_1 r^d ‖v‖_1² + E(v)/(c_J r²),   C_1 = ω_d(2π)^{−d}.

*Proof.* Split Plancherel's integral at |ξ| = r and use |v̂| ≤ ‖v‖_1. For |ξ| ≥ r, Lemma 4 and r ≤ 1
give 1 − Ĵ ≥ c_J r². ∎

**Lemma 6 (energy inequality).** For p ≥ 1, with v = |u|^p:

    d/dt ‖u‖_{2p}^{2p} ≤ −2E(v).

*Proof.* Let g = g_{2p}. Use the symmetry of J and ∫J = 1 to rewrite the linear part of (2.1):

    2p∫g(u)(J*u − u) = −p∫∫J(x−y)(g(u(x)) − g(u(y)))(u(x) − u(y)) dx dy.

Stroock–Varopoulos: with h(s) = |s|^{p−1}s we have g' = ((2p−1)/p²)(h')². Cauchy–Schwarz then gives

    (a−b)(g(a)−g(b)) ≥ ((2p−1)/p²)(h(a)−h(b))² ≥ ((2p−1)/p²)(|a|^p − |b|^p)².

So the linear part is ≤ −((2p−1)/p)·2E(v) ≤ −2E(v). The nonlinear part is ≤ 0 by Lemma 1. ∎

Write y_j(t) := ‖u(t)‖_{p_j}^{p_j} with p_j = 2^j. Lemmas 5 and 6 combine to

    y_{j+1}' ≤ −2c_J r² (y_{j+1} − C_1 r^d y_j²)   for every r = r(t) ∈ (0, 1].                    (4.1)

---

## 5. The iteration with constants uniform in p (proof of the Theorem)

**Why plain Moser iteration fails here.** The two inequalities above must be combined carefully.
* (4.1) alone (Fourier splitting) is lossy on spikes. Its damping rate is ≤ 2c_J, but the
  L^{2p}-mass of a spike decays at rate 2p. Forcing (4.1) to cover all times t ≳ p costs factors
  p^{dp/2}, hence (log t)^{const} in the final bound.
* Lemma 3 alone gives no gain in the decay rate.

The scheme below uses each inequality on its own time window inside [0, T]. All windows for all levels
fit in [0, 3T/4]. The levels stop at p_N ≈ log T, which is enough because (1+T)^{d/(2p_N)} ≤ e^{d/2}.

**Fixed constants.**
* k := d/(2c_J), so that α := 2c_J k = d.
* D := max{1, (e + 2C_1)k^{d/2}2^{3d/2}}.
* M̃ = max{1, ‖φ‖_1, ‖φ‖_∞}.

**Parameters for a given T ≥ 1.**
* N := min{n ≥ 0 : 2^n ≥ log(1+T)}.
* ℓ_A := c^{−1}[(d/2)log(1+T) + log(2^{N+1}M̃)].
* ℓ_B^j := (1+T)2^{−j−3}.
* T_0 := 0, s_j := T_j + ℓ_A, T_{j+1} := s_j + ℓ_B^j.

N ≤ 1 + log_2 log(1+T) and ℓ_A = O(log T). So there is T_* = T_*(d, J, M̃) such that
Nℓ_A + (1+T)/4 ≤ 3T/4 for T ≥ T_*, and then T_N ≤ 3T/4.

**Claim H_j (0 ≤ j ≤ N).** For s ∈ [T_j, T]:

    ‖u(s)‖_{p_j} ≤ Λ_j (1+T)^{−(d/2)(1−1/p_j)},   Λ_0 := M̃,   Λ_{j+1} := (D 2^{jd/2} K/c)^{1/p_{j+1}} Λ_j.

Every factor is ≥ 1, and

    Λ_j ≤ Λ_* := M̃ (DK/c) 2^{d/2},   since Σ_{j≥0} 2^{−j−1} = 1 and Σ_{j≥0} j2^{−j−1} = 1.

Λ_* does not depend on T.

* **H_0:** Corollary 2.
* **H_j ⇒ H_{j+1}.** Let p = p_j and κ := (K/c)^{1/(2p)} ≥ 1.

  *Phase A on [T_j, s_j].* Apply Lemma 3 with r = 2p and s = p, so θ = 1/(2p). Use ‖u(T_j)‖_{2p} ≤ M̃
  and H_j on [T_j, s_j]. The choice of ℓ_A gives e^{−cℓ_A}M̃ ≤ (1+T)^{−d/2}/(2p). Since κΛ_j ≥ 1:

      ‖u(s_j)‖_{2p} ≤ (1 + 1/(2p)) κΛ_j (1+T)^{−(d/2)(1−1/p)},
      so y_{j+1}(s_j) ≤ e (κΛ_j)^{2p} (1+T)^{−d(p−1)}.

  *Phase B on [s_j, T].* Take σ := s − s_j + k and r(s)² := k/σ ≤ 1 in (4.1). Then
  (σ^d y_{j+1})' ≤ dC_1k^{d/2}σ^{d/2−1}y_j². By H_j, y_j² ≤ Λ_j^{2p}(1+T)^{−d(p−1)} on [s_j, T].
  Integrating, and using (k/σ)^d ≤ (k/σ)^{d/2} and κ ≥ 1:

      y_{j+1}(s) ≤ (e + 2C_1)(k/σ)^{d/2} (κΛ_j)^{2p} (1+T)^{−d(p−1)}.

  For s ≥ T_{j+1} we have σ ≥ ℓ_B^j, so (k/σ)^{d/2} ≤ k^{d/2}2^{(j+3)d/2}(1+T)^{−d/2}. Since
  d(p−1) + d/2 = (d/2)(2p−1), this gives

      y_{j+1}(s) ≤ D2^{jd/2}(κΛ_j)^{2p}(1+T)^{−(d/2)(2p−1)}.

  Take the 2p-th root. Since 2p = p_{j+1}, κ = (K/c)^{1/p_{j+1}} and (D2^{jd/2})^{1/(2p)} =
  (D2^{jd/2})^{1/p_{j+1}}. This is H_{j+1}.

**Conclusion for T ≥ T_*.** Apply Lemma 3 with r = ∞, s = p_N and t_0 = T_N ≤ 3T/4, using H_N on
[T_N, T]. Since p_N ≥ log(1+T), (1+T)^{d/(2p_N)} ≤ e^{d/2}. So

    ‖u(T)‖_∞ ≤ e^{−cT/4} M̃ + (K/c)^{1/p_N} Λ_* (1+T)^{−(d/2)(1−1/p_N)}
             ≤ e^{−T/8} M̃ + (K/c) e^{d/2} Λ_* (1+T)^{−d/2}.

**For T < T_*:** ‖u(T)‖_∞ ≤ M̃ ≤ M̃(1+T_*)^{d/2}(1+T)^{−d/2}.

Hence ‖u(t)‖_∞ ≤ C(1+t)^{−d/2} for all t, with

    C = max{ M̃(1+T_*)^{d/2},  M̃ sup_t e^{−t/8}(1+t)^{d/2} + (K/c)e^{d/2}Λ_* },

which depends only on (d, c_J, K, c, ‖φ‖_1, ‖φ‖_∞). ∎

---

## 6. Remarks, and a check of the the suggested plan

1. **Linear lemma (L): true, and simpler than sketched.** J_b and J_s commute, so

       e^{τ(J*−I)} = e^{τ(J_b* − c)} e^{τ(J_s* − ε)}.

   The second factor is Markov. The first equals e^{−cτ}I + (kernel K_τ). Suppose J_b is compactly
   supported and positive near 0, and set P := J_b/c. Fourier analysis gives
   ‖P^{*n}‖_∞ ≤ Cn^{−d/2} for n ≥ 1. A Poisson average then gives ‖K_τ‖_∞ ≤ C(1+τ)^{−d/2}. Hence

       ‖S(τ)ψ‖_∞ ≤ e^{−cτ}‖ψ‖_∞ + C(1+τ)^{−d/2}‖ψ‖_1,

   and in particular unbounded J (with all J^{*n} unbounded) is harmless. The proof above does not use
   this lemma. Lemma 3 plays its role.

2. **Nonlinear Duhamel plan (N): fails below the critical exponent.** Any Duhamel argument that treats
   G*f(u) − f(u) as a perturbation of the linear flow, even with the derivative gain |Ĝ − 1| ≲ |ξ|,
   gives at best a bound of order t^{1/2 − dq/2} = t^{−d/2}·t^{1/2 − d(q−1)/2} for the Duhamel integral
   over [t/2, t]. This uses the L^p → L^∞ smoothing (1+τ)^{−d/(2p)}, the extra τ^{−1/2} and
   ‖f(u)‖_p ≲ s^{−dq/2 + d/(2p)}. It closes only for q ≥ 1 + 1/d, and it needs the first moment of G. In the subcritical range the convection is not
   perturbative.

   The energy method above avoids this altogether. Lemma 1 shows that the nonlinearity only dissipates
   every L^r norm. This is also why the constant is independent of q and G, and why no moment
   hypotheses enter.

3. **Range of q.** The proof works for every q ≥ 1. Lemma 1 holds for all q > 0. Well-posedness in X
   uses q ≥ 1. The paper's range q > 1 is covered, including the subcritical range 1 < q < 1 + 1/d
   that the paper leaves open for the asymptotic profile. (We do not settle the profile, only the
   L^∞ rate.) Sign-changing data are included. No comparison principle is needed.

4. **(1.5) with constant independent of p** follows from the Theorem by interpolation. It is also
   reproved here without Fourier-splitting results from [14], under weaker hypotheses: no second
   moment of J, no moments of G.

5. **Masses ≠ 1.** For the variant with ∫J and ∫G arbitrary (the paper's remark on line 107), the
   same proof applies after rescaling time by ∫J. The G-term G*f(u) − (∫G)f(u) still satisfies
   Lemma 1, by the same Young argument with the factor ∫G on both sides.

---

## 7. Numerical sanity check (d = 1)

Scripts: `sanity_d1.py` (q = 1.5, 2, 3, to t = 2000) and `sanity_d1_long.py` (linear and q = 3, to
t = 8000). Logs: `sanity_d1.out` and `sanity_d1_long.out`.

Setup:
* J(x) = |x|^{−1/2}/4 on [−1, 1]. It is unbounded, symmetric, and positive near 0.
* G = ½·1_{[0,2]}. It is non-symmetric, with mean B = 1.
* Sign-changing data with a spike of height 20.
* Periodic grid of length 1000, dx = 0.1, cell-averaged kernels, FFT convolution, RK4.
* The mass near the grid edge at the final time is ~1e−13, so wrap-around is negligible.

Results:

| t | (1+t)^{1/2}‖u‖_∞, q = 1.5 (subcritical) | q = 2 (critical) | q = 3 | linear |
|---|---|---|---|---|
| 1 | 3.84 | 3.10 | 2.46 | – |
| 100 | 3.33 | 3.30 | 3.81 | 10.82 |
| 1000 | 2.47 | 3.30 | 5.29 | 10.11 |
| 2000 | 2.22 | 3.29 | 5.80 | 10.04 |
| 8000 | – | – | 6.85 | 9.98 |

* All columns stay bounded.
* The subcritical q = 1.5 decays faster than t^{−1/2}, as expected.
* q = 3 rises slowly towards the heat value m/√(4πAt)·√t = 9.99, which is the supercritical limit
  profile.
* The mass ∫u = 11.2 is conserved to 5 digits.

Replay:

    python -I sanity_d1.py
    python -I sanity_d1_long.py

## 8. Gaps

* **Well-posedness (§2).** Only sketched, as standard Picard plus a priori bounds. The paper omits it
  too.
* **Differentiability of Φ_r.** We use that Φ_r is C^1 for r > 1, from the Fréchet differentiability
  of w ↦ ∫|w|^r on L^1 ∩ L^∞. This is standard and was not written out in detail.
* **Checking.** No other gap is known. The argument has not been machine-checked and not peer reviewed.
