/-
N22 · The conjectured qutrit value `v_3 = (1 + 4 cos(π/9))/6` (Hesse SIC).

Paper correspondence:
* `N22.vHesse`              — the number `(1 + 4 cos(π/9))/6` of the Hesse conjecture
* `N22.vHesse_cubic`        — it is a root of `72 v^3 - 36 v^2 - 18 v + 1`
* `N22.vHesse_bounds`       — rational isolation `0.79312 < v < 0.79313`
* `N22.hesseCubic_unique_root`, `N22.hesseCubic_unique_root_ge_half`
                            — it is the only root of the cubic in that interval
                              (indeed the only root `≥ 1/2`)
-/
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Complex

namespace N22

open Real

/-- The Hesse value `(1 + 4 cos(π/9))/6`, conjectured to equal `v_3`. -/
noncomputable def vHesse : ℝ := (1 + 4 * Real.cos (Real.pi / 9)) / 6

/-- The cubic `72 x^3 - 36 x^2 - 18 x + 1` whose largest root is `vHesse`. -/
def hesseCubic (x : ℝ) : ℝ := 72 * x ^ 3 - 36 * x ^ 2 - 18 * x + 1

/-- `vHesse` is a root of `72 v^3 - 36 v^2 - 18 v + 1`. -/
theorem vHesse_cubic : 72 * vHesse ^ 3 - 36 * vHesse ^ 2 - 18 * vHesse + 1 = 0 := by
  have h3 : Real.cos (3 * (Real.pi / 9)) = 4 * Real.cos (Real.pi / 9) ^ 3
      - 3 * Real.cos (Real.pi / 9) := Real.cos_three_mul _
  have hpi : 3 * (Real.pi / 9) = Real.pi / 3 := by ring
  rw [hpi, Real.cos_pi_div_three] at h3
  unfold vHesse
  linear_combination (-(16 : ℝ) / 3) * h3

/-- `cos(π/9) > 1/2`, hence `vHesse > 1/2`. -/
lemma cos_pi_div_nine_gt_half : 1 / 2 < Real.cos (Real.pi / 9) := by
  have h := Real.cos_lt_cos_of_nonneg_of_le_pi_div_two (x := Real.pi / 9) (y := Real.pi / 3)
    (by positivity) (by linarith [Real.pi_pos]) (by linarith [Real.pi_pos])
  rwa [Real.cos_pi_div_three] at h

lemma half_lt_vHesse : 1 / 2 < vHesse := by
  unfold vHesse
  linarith [cos_pi_div_nine_gt_half]

/-- The cubic is strictly increasing on `[1/2, ∞)`. -/
lemma hesseCubic_strictMonoOn : StrictMonoOn hesseCubic (Set.Ici (1 / 2)) := by
  intro x hx y hy hxy
  simp only [Set.mem_Ici] at hx hy
  unfold hesseCubic
  have hs : 0 ≤ x - 1 / 2 := by linarith
  have ht : 0 < y - x := by linarith
  have key : hesseCubic y - hesseCubic x =
      (y - x) * (72 * ((x - 1/2) ^ 2 + (x - 1/2) * (y - 1/2) + (y - 1/2) ^ 2)
        + 72 * ((x - 1/2) + (y - 1/2))) := by
    unfold hesseCubic; ring
  unfold hesseCubic at key
  have hpos : 0 < (y - x) * (72 * ((x - 1/2) ^ 2 + (x - 1/2) * (y - 1/2) + (y - 1/2) ^ 2)
        + 72 * ((x - 1/2) + (y - 1/2))) := by
    apply mul_pos ht
    have h1 : 0 ≤ (x - 1/2) ^ 2 + (x - 1/2) * (y - 1/2) + (y - 1/2) ^ 2 := by
      have : 0 ≤ (x - 1/2) * (y - 1/2) := mul_nonneg hs (by linarith)
      positivity
    nlinarith
  linarith

/-- Rational isolation of `vHesse`: `0.79312 < vHesse < 0.79313`. -/
theorem vHesse_bounds : (79312 : ℝ) / 100000 < vHesse ∧ vHesse < 79313 / 100000 := by
  have hv : hesseCubic vHesse = 0 := by unfold hesseCubic; exact vHesse_cubic
  have hmono := hesseCubic_strictMonoOn
  have hhalf := half_lt_vHesse
  have ha : hesseCubic (79312 / 100000) < 0 := by unfold hesseCubic; norm_num
  have hb : 0 < hesseCubic (79313 / 100000) := by unfold hesseCubic; norm_num
  constructor
  · by_contra h
    push Not at h
    rcases h.lt_or_eq with h | h
    · have := hmono (a := vHesse) (b := 79312 / 100000) (by simp; linarith)
        (by simp; norm_num) h
      linarith
    · rw [h] at hv; linarith
  · by_contra h
    push Not at h
    rcases h.lt_or_eq with h | h
    · have := hmono (a := 79313 / 100000) (b := vHesse) (by simp; norm_num)
        (by simp; linarith) h
      linarith
    · rw [← h] at hv; linarith

/-- `vHesse` is the only root of `72 x^3 - 36 x^2 - 18 x + 1` with `x ≥ 1/2`. -/
theorem hesseCubic_unique_root_ge_half (x : ℝ) (hx : 1 / 2 ≤ x)
    (h : 72 * x ^ 3 - 36 * x ^ 2 - 18 * x + 1 = 0) : x = vHesse := by
  have hv : hesseCubic vHesse = 0 := by unfold hesseCubic; exact vHesse_cubic
  have hx' : hesseCubic x = 0 := by unfold hesseCubic; exact h
  exact hesseCubic_strictMonoOn.injOn (by simpa using hx)
    (by simpa using half_lt_vHesse.le) (hx'.trans hv.symm)

/-- `vHesse` is the unique root of `72 x^3 - 36 x^2 - 18 x + 1` in `[0.79312, 0.79313]`. -/
theorem hesseCubic_unique_root (x : ℝ) (h1 : (79312 : ℝ) / 100000 ≤ x)
    (_h2 : x ≤ 79313 / 100000) (h : 72 * x ^ 3 - 36 * x ^ 2 - 18 * x + 1 = 0) :
    x = vHesse :=
  hesseCubic_unique_root_ge_half x (by linarith) h

/-- Existence and uniqueness of the root in the isolating interval, in `∃!` form. -/
theorem hesseCubic_existsUnique_root :
    ∃! x : ℝ, (79312 : ℝ) / 100000 < x ∧ x < 79313 / 100000 ∧
      72 * x ^ 3 - 36 * x ^ 2 - 18 * x + 1 = 0 :=
  ⟨vHesse, ⟨vHesse_bounds.1, vHesse_bounds.2, vHesse_cubic⟩,
    fun x hx => hesseCubic_unique_root x hx.1.le hx.2.1.le hx.2.2⟩

end N22
