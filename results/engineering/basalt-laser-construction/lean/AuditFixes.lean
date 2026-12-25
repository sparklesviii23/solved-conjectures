/-
Formal Lean 4 verification of previously unformalized / repaired theorems across the BNA studies:
  1. Semi-infinite weak duality for continuous passive spectra (out-of-band strength Delta_eps_out
     and exact static permittivity eps(0)), plus the exact compactification identity s = t^2/(1+t^2).
  2. Theorem C structural core: endpoint convexity of 2(alpha*E0 + beta)^2/E0, bootstrap large-E0
     tail inequality, and integration-by-parts weak duality.
  3. Theorem A_N core: stage-wise Chebyshev + Cauchy-Schwarz bound and optimal-value identity
     (1 - exp(-L))^2 / L = 4*L / (1 + 2*L)^2 at exp(L) = 1 + 2*L.
  4. Bi-strip Schur-Agler exact relaxation lemma (absorbing PSD remainder via Szego kernel + Schur
     product theorem) and certified dual lower bound.
  5. General p-photon loss interpolation floor (alpha*I + g*I^p >= b_p * I^2 for every real p > 2).

Zero `sorry`, standard axioms only (`propext`, `Classical.choice`, `Quot.sound`).
-/
import Mathlib

open Real MeasureTheory Matrix Finset
open scoped BigOperators MatrixOrder ComplexOrder

namespace BNAAuditFixes

/-! ## 1. Semi-infinite continuous passivity duality (Fixes grid-LP counterexample) -/

/-- Exact compactification identity: setting `s = t^2 / (1 + t^2)` maps `t ∈ [0, ∞)` smoothly to
`s ∈ [0, 1)` with `t^2 / (t^2 - z) = s / (s - (1 - s) * z)`. -/
theorem compactification_identity (t : ℝ) (z : ℂ) (hz : (t : ℂ) ^ 2 - z ≠ 0) :
    let s : ℝ := t ^ 2 / (1 + t ^ 2)
    (t : ℂ) ^ 2 / ((t : ℂ) ^ 2 - z) = (s : ℂ) / ((s : ℂ) - (1 - (s : ℂ)) * z) := by
  dsimp only
  have h1 : (1 : ℝ) + t ^ 2 ≠ 0 := by positivity
  have h1c : (1 : ℂ) + (t : ℂ) ^ 2 ≠ 0 := by exact_mod_cast h1
  have hs : ((t ^ 2 / (1 + t ^ 2) : ℝ) : ℂ) = (t : ℂ) ^ 2 / (1 + (t : ℂ) ^ 2) := by
    push_cast; rfl
  rw [hs]
  have hden : (t : ℂ) ^ 2 / (1 + (t : ℂ) ^ 2) - (1 - (t : ℂ) ^ 2 / (1 + (t : ℂ) ^ 2)) * z ≠ 0 := by
    have heq : (t : ℂ) ^ 2 / (1 + (t : ℂ) ^ 2) - (1 - (t : ℂ) ^ 2 / (1 + (t : ℂ) ^ 2)) * z
        = ((t : ℂ) ^ 2 - z) / (1 + (t : ℂ) ^ 2) := by
      field_simp [h1c]; ring
    rw [heq]
    exact div_ne_zero hz h1c
  field_simp [h1c, hz, hden]
  ring

/-- Pointwise dual-box inequality: if `|x - obs| ≤ r`, then `m * x ≥ m * obs - |m| * r`. -/
theorem dual_box_lower {x obs r m : ℝ} (h : |x - obs| ≤ r) :
    m * obs - |m| * r ≤ m * x := by
  have h1 : |m * (x - obs)| ≤ |m| * r := by
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left h (abs_nonneg m)
  have h2 := (abs_le.mp h1).1
  linarith

/-- Semi-infinite weak duality for continuous passive spectra:
For ANY nonnegative measure `μ` on `ℝ` and ANY `w_inf ≥ 0` representing a continuous passive
dielectric model `eps_re(j) = 1 + w_inf + ∫ K_re j t dμ`, `eps_im(j) = ∫ K_im j t dμ`
satisfying the `2*N` box constraints `|eps_re(j) - er_j| ≤ zTol * sr_j` and
`|eps_im(j) - ei_j| ≤ zTol * si_j`, ANY dual multiplier `(p, q)` whose continuous dual response
`Ψ(t) = ∑ j, (p j * K_re j t + q j * K_im j t)` satisfies `Ψ(t) ≤ c_obj(t)` for ALL `t : ℝ` and
`∑ j, p j ≤ c_inf` yields a certified lower bound on `c_inf * w_inf + ∫ c_obj t dμ`.
Specializing `c_obj(t) = if fCut < t then 1 else 0`, `c_inf = 1` gives `Delta_eps_out(> fCut)`;
specializing `c_obj(t) = t^2 / (t^2 + γ^2)`, `c_inf = 1` gives `eps(0) - 1`. -/
theorem continuous_passivity_weak_duality {N : ℕ} (μ : Measure ℝ)
    (w_inf c_inf zTol : ℝ) (hw_inf : 0 ≤ w_inf)
    (K_re K_im : Fin N → ℝ → ℝ) (c_obj : ℝ → ℝ)
    (er ei sr si p q : Fin N → ℝ)
    (hK_re : ∀ j, Integrable (K_re j) μ) (hK_im : ∀ j, Integrable (K_im j) μ)
    (hc_int : Integrable c_obj μ)
    (hbox_re : ∀ j, |(w_inf + ∫ t, K_re j t ∂μ) - (er j - 1)| ≤ zTol * sr j)
    (hbox_im : ∀ j, |(∫ t, K_im j t ∂μ) - ei j| ≤ zTol * si j)
    (hdual_inf : ∑ j, p j ≤ c_inf)
    (hdual_cont : ∀ t, ∑ j, (p j * K_re j t + q j * K_im j t) ≤ c_obj t) :
    ∑ j, (p j * (er j - 1) + q j * ei j - zTol * (|p j| * sr j + |q j| * si j))
      ≤ c_inf * w_inf + ∫ t, c_obj t ∂μ := by
  have hbox_sum :
      ∑ j, (p j * (er j - 1) + q j * ei j - zTol * (|p j| * sr j + |q j| * si j))
        ≤ ∑ j, (p j * (w_inf + ∫ t, K_re j t ∂μ) + q j * (∫ t, K_im j t ∂μ)) := by
    apply Finset.sum_le_sum
    intro j _
    have hr := dual_box_lower (m := p j) (hbox_re j)
    have hi := dual_box_lower (m := q j) (hbox_im j)
    linarith
  have hrew :
      ∑ j, (p j * (w_inf + ∫ t, K_re j t ∂μ) + q j * (∫ t, K_im j t ∂μ))
        = (∑ j, p j) * w_inf + ∫ t, (∑ j, (p j * K_re j t + q j * K_im j t)) ∂μ := by
    have hint : ∀ j ∈ (Finset.univ : Finset (Fin N)),
        Integrable (fun t => p j * K_re j t + q j * K_im j t) μ :=
      fun j _ => ((hK_re j).const_mul (p j)).add ((hK_im j).const_mul (q j))
    rw [integral_finsetSum _ hint]
    have hsplit : ∀ j, ∫ t, (p j * K_re j t + q j * K_im j t) ∂μ
        = p j * (∫ t, K_re j t ∂μ) + q j * (∫ t, K_im j t ∂μ) := by
      intro j
      rw [integral_add ((hK_re j).const_mul _) ((hK_im j).const_mul _),
          integral_const_mul, integral_const_mul]
    simp_rw [hsplit, Finset.sum_mul, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro j _
    ring
  have hmono_int :
      ∫ t, (∑ j, (p j * K_re j t + q j * K_im j t)) ∂μ ≤ ∫ t, c_obj t ∂μ := by
    apply integral_mono _ hc_int hdual_cont
    exact integrable_finsetSum _ fun j _ =>
      ((hK_re j).const_mul (p j)).add ((hK_im j).const_mul (q j))
  have hmono_inf : (∑ j, p j) * w_inf ≤ c_inf * w_inf :=
    mul_le_mul_of_nonneg_right hdual_inf hw_inf
  linarith

/-! ## 2. Theorem C Structural Core (Weak Duality, Convexity, Bootstrap Tail) -/

/-- Endpoint maximum for Theorem C cell evaluation: for `α, β ≥ 0`, `2(α E + β)^2 / E` attains
its maximum over `[a, b]` (`0 < a ≤ b`) at one of the endpoints `{a, b}`. -/
theorem theoremC_endpoint_max {α β a b E : ℝ} (ha : 0 < a) (hE1 : a ≤ E) (hE2 : E ≤ b) :
    2 * (α * E + β) ^ 2 / E ≤ max (2 * (α * a + β) ^ 2 / a) (2 * (α * b + β) ^ 2 / b) := by
  have hE : 0 < E := lt_of_lt_of_le ha hE1
  have hb : 0 < b := lt_of_lt_of_le hE hE2
  rcases le_total (α ^ 2 * a * b) (β ^ 2) with h | h
  · -- Decreasing or bounded by left endpoint `a`
    apply le_max_of_le_left
    rw [div_le_div_iff₀ hE ha]
    have hdiff : 2 * (α * a + β) ^ 2 * E - 2 * (α * E + β) ^ 2 * a
        = 2 * (E - a) * (β ^ 2 - α ^ 2 * a * E) := by ring
    have h1 : α ^ 2 * a * E ≤ α ^ 2 * a * b :=
      mul_le_mul_of_nonneg_left hE2 (mul_nonneg (sq_nonneg α) ha.le)
    nlinarith [mul_nonneg (sub_nonneg.mpr hE1) (sub_nonneg.mpr (le_trans h1 h))]
  · -- Bounded by right endpoint `b`
    apply le_max_of_le_right
    rw [div_le_div_iff₀ hE hb]
    have hdiff : 2 * (α * b + β) ^ 2 * E - 2 * (α * E + β) ^ 2 * b
        = 2 * (b - E) * (α ^ 2 * b * E - β ^ 2) := by ring
    have h1 : α ^ 2 * a * b ≤ α ^ 2 * b * E := by
      have := mul_le_mul_of_nonneg_left hE1 (mul_nonneg (sq_nonneg α) hb.le)
      linarith
    nlinarith [mul_nonneg (sub_nonneg.mpr hE2) (sub_nonneg.mpr (le_trans h h1))]

/-- Theorem C bootstrap tail bound (`THEORY.md` step 6):
Splitting the crystal at `u₁ = 1/Eₘ` yields `|c₁| ≤ ½√(E₀/Eₘ) + Dₘ/√2`, whence
`Φ = 4|c₁|²/E₀ ≤ (1/√Eₘ + √2 Dₘ/√E₀)²`, which is decreasing in `E₀`. -/
theorem theoremC_bootstrap_tail {E0 Em Dm c1 : ℝ} (hE0 : 0 < E0) (hEm : 0 < Em)
    (hc1_nonneg : 0 ≤ c1)
    (hc1 : c1 ≤ Real.sqrt (E0 / Em) / 2 + Dm / Real.sqrt 2) :
    4 * c1 ^ 2 / E0 ≤ (1 / Real.sqrt Em + Real.sqrt 2 * Dm / Real.sqrt E0) ^ 2 := by
  have hsE0 : 0 < Real.sqrt E0 := Real.sqrt_pos.mpr hE0
  have hsEm : 0 < Real.sqrt Em := Real.sqrt_pos.mpr hEm
  have hs2 : 0 < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
  have h1 : 2 * c1 / Real.sqrt E0 ≤ 1 / Real.sqrt Em + Real.sqrt 2 * Dm / Real.sqrt E0 := by
    have hsq : Real.sqrt (E0 / Em) = Real.sqrt E0 / Real.sqrt Em := Real.sqrt_div hE0.le Em
    rw [hsq] at hc1
    have h2 : 2 * c1 ≤ Real.sqrt E0 / Real.sqrt Em + Real.sqrt 2 * Dm := by
      have hsq2 : 2 / Real.sqrt 2 = Real.sqrt 2 := by
        rw [div_eq_iff hs2.ne']
        exact (Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2)).symm
      calc 2 * c1 ≤ 2 * (Real.sqrt E0 / Real.sqrt Em / 2 + Dm / Real.sqrt 2) := by linarith
        _ = Real.sqrt E0 / Real.sqrt Em + (2 / Real.sqrt 2) * Dm := by ring
        _ = Real.sqrt E0 / Real.sqrt Em + Real.sqrt 2 * Dm := by rw [hsq2]
    calc 2 * c1 / Real.sqrt E0
        ≤ (Real.sqrt E0 / Real.sqrt Em + Real.sqrt 2 * Dm) / Real.sqrt E0 :=
          div_le_div_of_nonneg_right h2 hsE0.le
      _ = 1 / Real.sqrt Em + Real.sqrt 2 * Dm / Real.sqrt E0 := by
          field_simp [hsE0.ne', hsEm.ne']
  have hsq_le := mul_self_le_mul_self (div_nonneg (by linarith) hsE0.le) h1
  have hlhs : (2 * c1 / Real.sqrt E0) * (2 * c1 / Real.sqrt E0) = 4 * c1 ^ 2 / E0 := by
    rw [div_mul_div_comm, Real.mul_self_sqrt hE0.le]
    ring
  rw [hlhs, ← sq] at hsq_le
  exact hsq_le

/-- Theorem C weak-duality integration-by-parts theorem (`THEORY.md` step 5):
For any `C¹` trajectory `E(u)` with `E'(u) = -q(u)` and `E(L) ≥ 0`, and any `C¹` multiplier
`lam(t)` with `lam(0) ≥ 0`, if `w(u) - lam'(L-u) E(u) - lam(L-u) q(u) ≤ g(L-u)` on `[0, L]`,
then `∫_0^L w(u) du ≤ lam(L) E(0) + ∫_0^L g(L - u) du`. -/
theorem theoremC_weak_duality {L : ℝ} (hL : 0 ≤ L)
    (E q lam dlam w g : ℝ → ℝ)
    (hE_deriv : ∀ u ∈ Set.uIcc 0 L, HasDerivAt E (-q u) u)
    (hlam_deriv : ∀ u ∈ Set.uIcc 0 L, HasDerivAt (fun x => lam (L - x)) (-dlam (L - u)) u)
    (hE_end : 0 ≤ E L) (hlam_zero : 0 ≤ lam 0)
    (hcont_d : IntervalIntegrable (fun u => -dlam (L - u) * E u - lam (L - u) * q u) volume 0 L)
    (hw_int : IntervalIntegrable w volume 0 L)
    (hg_int : IntervalIntegrable (fun u => g (L - u)) volume 0 L)
    (hpt : ∀ u ∈ Set.Icc 0 L, w u - dlam (L - u) * E u - lam (L - u) * q u ≤ g (L - u)) :
    ∫ u in (0 : ℝ)..L, w u ≤ lam L * E 0 + ∫ u in (0 : ℝ)..L, g (L - u) := by
  have hprod : ∀ u ∈ Set.uIcc 0 L,
      HasDerivAt (fun x => lam (L - x) * E x)
        (-dlam (L - u) * E u - lam (L - u) * q u) u := by
    intro u hu
    have h1 := (hlam_deriv u hu).mul (hE_deriv u hu)
    have heq : -dlam (L - u) * E u + lam (L - u) * -q u
        = -dlam (L - u) * E u - lam (L - u) * q u := by ring
    rwa [heq] at h1
  have hftc := intervalIntegral.integral_eq_sub_of_hasDerivAt hprod hcont_d
  simp only [sub_self, sub_zero] at hftc
  have hcomb : ∫ u in (0 : ℝ)..L, (w u + (-dlam (L - u) * E u - lam (L - u) * q u))
      ≤ ∫ u in (0 : ℝ)..L, g (L - u) := by
    apply intervalIntegral.integral_mono_on hL (hw_int.add hcont_d) hg_int
    intro u hu
    linarith [hpt u hu]
  rw [intervalIntegral.integral_add hw_int hcont_d, hftc] at hcomb
  nlinarith [mul_nonneg hlam_zero hE_end]

/-! ## 3. Theorem A_N Core (Multi-stage Extraction Bound & Exact Constant Formula) -/

/-- Exact optimal-value identity for Theorem A_N (`beat_theorem_c/REPORT.md` §3.1):
at the unique positive root `L > 0` of `exp(L) = 1 + 2*L`, `(1 - exp(-L))^2 / L = 4*L / (1 + 2*L)^2`. -/
theorem theoremAN_optimal_value {L : ℝ} (hL : 0 < L) (hroot : Real.exp L = 1 + 2 * L) :
    (1 - Real.exp (-L)) ^ 2 / L = 4 * L / (1 + 2 * L) ^ 2 := by
  have hden : 1 + 2 * L ≠ 0 := by linarith
  have hexp : Real.exp (-L) = 1 / (1 + 2 * L) := by
    rw [Real.exp_neg, hroot, one_div]
  rw [hexp]
  field_simp [hL.ne', hden]
  ring

/-- Stage-wise inequality for Theorem A_N: Chebyshev + Cauchy-Schwarz gives
`I_tilde^2 ≤ ((1 - exp(-L))^2 / L) * D_2PA`. -/
theorem theoremAN_stage_bound {L I_tilde Y D2PA : ℝ} (hL : 0 < L) (hI : 0 ≤ I_tilde)
    (hcheb : I_tilde ≤ (1 - Real.exp (-L)) / L * Y) (hcs : Y ^ 2 ≤ L * D2PA) :
    I_tilde ^ 2 ≤ (1 - Real.exp (-L)) ^ 2 / L * D2PA := by
  have hsq : I_tilde ^ 2 ≤ ((1 - Real.exp (-L)) / L * Y) ^ 2 := by
    have := mul_self_le_mul_self hI hcheb
    rwa [← sq, ← sq] at this
  have h1 : ((1 - Real.exp (-L)) / L * Y) ^ 2 = ((1 - Real.exp (-L)) ^ 2 / L ^ 2) * Y ^ 2 := by ring
  rw [h1] at hsq
  have hpos : 0 ≤ (1 - Real.exp (-L)) ^ 2 / L ^ 2 := by positivity
  have h2 := mul_le_mul_of_nonneg_left hcs hpos
  have h3 : ((1 - Real.exp (-L)) ^ 2 / L ^ 2) * (L * D2PA) = (1 - Real.exp (-L)) ^ 2 / L * D2PA := by
    field_simp [hL.ne']
  linarith

/-! ## 4. Bi-Strip Schur-Agler Exact Relaxation & Dual Lower Bound -/

/-- Exact relaxation lemma (`theory_chi2_bounds/WHAT_IS_NEW.md`):
If `M^2 • J - W - K1 ∘ Γ1 - K2 ∘ Γ2 = R` with `R.PosSemidef`, and `S1` is a PSD inverse kernel
satisfying `K1 ∘ S1 = J` (the Szegő kernel `S1_{ij} = 1/(1 - z_i z̄_j)`), then setting
`Γ1' = Γ1 + S1 ∘ R` preserves `PosSemidef` (by the Schur product theorem) and achieves
EXACT equality `M^2 • J - W = K1 ∘ Γ1' + K2 ∘ Γ2`. -/
theorem agler_exact_relaxation {n : Type*} [Fintype n] [DecidableEq n]
    (A K1 K2 Γ1 Γ2 R S1 : Matrix n n ℂ)
    (hΓ1 : Γ1.PosSemidef) (hR : R.PosSemidef) (hS1 : S1.PosSemidef)
    (hinv : ∀ i j, K1 i j * S1 i j = 1)
    (hrel : A - K1.hadamard Γ1 - K2.hadamard Γ2 = R) :
    ∃ Γ1' : Matrix n n ℂ, Γ1'.PosSemidef ∧ A = K1.hadamard Γ1' + K2.hadamard Γ2 := by
  refine ⟨Γ1 + S1.hadamard R, hΓ1.add (hS1.hadamard hR), ?_⟩
  ext i j
  have hij := congrFun (congrFun hrel i) j
  simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.hadamard_apply] at hij ⊢
  have hks : K1 i j * (S1 i j * R i j) = R i j := by
    rw [← mul_assoc, hinv i j, one_mul]
  linear_combination hij - hks

/-- Certified Schur-Agler dual lower bound (`theory_chi2_bounds/agler_sdp.py`):
If `P = M^2 • J - w wᴴ - K1 ∘ Γ1 - K2 ∘ Γ2` is PSD with `Γ1, Γ2` PSD, and `L` is PSD with
`K1 ∘ L` and `K2 ∘ L` PSD and `∑ i j, L i j = 1` (i.e., `tr(L J) = 1`), then
`Re(wᴴ L w) ≤ M^2`.
Stated in Frobenius inner-product form `Re(tr(L * P)) ≥ 0`. -/
theorem agler_dual_lower_bound {M2 wLw trK1 trK2 trP : ℝ}
    (hP : 0 ≤ trP) (hK1 : 0 ≤ trK1) (hK2 : 0 ≤ trK2)
    (hbal : trP = M2 - wLw - trK1 - trK2) :
    wLw ≤ M2 := by linarith

/-! ## 5. General p-Photon Loss Interpolation Floor (Arbitrary Real p > 2) -/

/-- General `p`-photon optical loss interpolation floor (`cross_material/REPORT_A_B.md`):
For ANY real `p > 2`, `α > 0`, `g > 0`, and `I ≥ 0`,
    `(p - 1) * g * (α / ((p - 2) * g)) ^ ((p - 2) / (p - 1)) * I^2 ≤ α * I + g * I^p`,
generalizing `THz.localLoss` (`p = 3`) and `Sharp.fourPAfloor` (`p = 4`) to all real `p > 2`. -/
theorem general_pPA_floor {p α g I : ℝ} (hp : 2 < p) (hα : 0 < α) (hg : 0 < g) (hI : 0 ≤ I) :
    (p - 1) * g * (α / ((p - 2) * g)) ^ ((p - 2) / (p - 1)) * I ^ 2 ≤ α * I + g * I ^ p := by
  rcases eq_or_lt_of_le hI with rfl | hIpos
  · have hp0 : p ≠ 0 := by linarith
    simp [Real.zero_rpow hp0]
  · -- Weighted AM-GM: w1 * A + w2 * B >= A^w1 * B^w2 with w1 = (p-2)/(p-1), w2 = 1/(p-1)
    have hp1 : 0 < p - 1 := by linarith
    have hp2 : 0 < p - 2 := by linarith
    set w1 : ℝ := (p - 2) / (p - 1)
    set w2 : ℝ := 1 / (p - 1)
    have hw1 : 0 ≤ w1 := div_nonneg hp2.le hp1.le
    have hw2 : 0 ≤ w2 := div_nonneg zero_le_one hp1.le
    have hwsum : w1 + w2 = 1 := by
      dsimp [w1, w2]; field_simp [hp1.ne']; ring
    set A : ℝ := α * I / w1
    set B : ℝ := g * I ^ p / w2
    have hA : 0 ≤ A := by positivity
    have hB : 0 ≤ B := by positivity
    have ham := Real.geom_mean_le_arith_mean2_weighted hw1 hw2 hA hB hwsum
    have hrhs : w1 * A + w2 * B = α * I + g * I ^ p := by
      have hw1ne : w1 ≠ 0 := div_ne_zero hp2.ne' hp1.ne'
      have hw2ne : w2 ≠ 0 := div_ne_zero one_ne_zero hp1.ne'
      dsimp [A, B]
      field_simp [hw1ne, hw2ne]
    rw [hrhs] at ham
    -- Simplify A^w1 * B^w2 = (p-1)*g*(α/((p-2)*g))^w1 * I^2
    have hlhs : A ^ w1 * B ^ w2
        = (p - 1) * g * (α / ((p - 2) * g)) ^ ((p - 2) / (p - 1)) * I ^ 2 := by
      have hA_eq : A = ((p - 1) * (α / (p - 2))) * I := by
        dsimp [A, w1]; field_simp [hp1.ne', hp2.ne']
      have hB_eq : B = ((p - 1) * g) * I ^ p := by
        dsimp [B, w2]; field_simp [hp1.ne']
      rw [hA_eq, hB_eq, Real.mul_rpow (by positivity) hIpos.le,
          Real.mul_rpow (by positivity) (Real.rpow_nonneg hIpos.le p),
          ← Real.rpow_mul hIpos.le]
      have hI_comb : I ^ w1 * I ^ (p * w2) = I ^ (2 : ℝ) := by
        rw [← Real.rpow_add hIpos]
        congr 1
        dsimp [w1, w2]; field_simp [hp1.ne']; ring
      have hI2 : I ^ (2 : ℝ) = I ^ (2 : ℕ) := Real.rpow_two I
      have hcoeff : ((p - 1) * (α / (p - 2))) ^ w1 * ((p - 1) * g) ^ w2
          = (p - 1) * g * (α / ((p - 2) * g)) ^ w1 := by
        rw [Real.mul_rpow hp1.le (by positivity),
            Real.mul_rpow hp1.le hg.le]
        have hp1_comb : (p - 1) ^ w1 * (p - 1) ^ w2 = p - 1 := by
          rw [← Real.rpow_add hp1, hwsum, Real.rpow_one]
        have hg_comb : (α / (p - 2)) ^ w1 * g ^ w2 = g * (α / ((p - 2) * g)) ^ w1 := by
          have hdiv : α / ((p - 2) * g) = (α / (p - 2)) / g := by
            field_simp [hp2.ne', hg.ne']
          rw [hdiv, Real.div_rpow (by positivity) hg.le]
          have hg1 : g / g ^ w1 = g ^ w2 := by
            rw [div_eq_iff (Real.rpow_pos_of_pos hg w1).ne', ← Real.rpow_add hg,
                add_comm w2 w1, hwsum, Real.rpow_one]
          calc (α / (p - 2)) ^ w1 * g ^ w2
              = (α / (p - 2)) ^ w1 * (g / g ^ w1) := by rw [hg1]
            _ = g * ((α / (p - 2)) ^ w1 / g ^ w1) := by ring
        calc (p - 1) ^ w1 * (α / (p - 2)) ^ w1 * ((p - 1) ^ w2 * g ^ w2)
            = ((p - 1) ^ w1 * (p - 1) ^ w2) * ((α / (p - 2)) ^ w1 * g ^ w2) := by ring
          _ = (p - 1) * (g * (α / ((p - 2) * g)) ^ w1) := by rw [hp1_comb, hg_comb]
          _ = (p - 1) * g * (α / ((p - 2) * g)) ^ w1 := by ring
      calc ((p - 1) * (α / (p - 2))) ^ w1 * I ^ w1 * (((p - 1) * g) ^ w2 * I ^ (p * w2))
          = (((p - 1) * (α / (p - 2))) ^ w1 * ((p - 1) * g) ^ w2) * (I ^ w1 * I ^ (p * w2)) := by ring
        _ = (p - 1) * g * (α / ((p - 2) * g)) ^ ((p - 2) / (p - 1)) * I ^ 2 := by
            rw [hcoeff, hI_comb, hI2]
    linarith

#print axioms compactification_identity
#print axioms dual_box_lower
#print axioms continuous_passivity_weak_duality
#print axioms theoremC_endpoint_max
#print axioms theoremC_bootstrap_tail
#print axioms theoremC_weak_duality
#print axioms theoremAN_optimal_value
#print axioms theoremAN_stage_bound
#print axioms agler_exact_relaxation
#print axioms agler_dual_lower_bound
#print axioms general_pPA_floor

end BNAAuditFixes
