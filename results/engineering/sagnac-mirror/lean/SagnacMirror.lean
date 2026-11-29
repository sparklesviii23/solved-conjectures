import Mathlib

/-!
# Algebraic and differential certificates for the scalar Sagnac model

The formalization targets in this source are the constant-bias symmetry, chain-rule
formula at a time where the phase solves the scalar ODE, subtraction at a
pair of visits to one phase, calibration identities and uniqueness, and the
tangent-slope cancellation used in the stability proof. This file does not
construct the two visits, formalize existence/uniqueness for the switched ODE,
or prove the compact-prior quantitative stability theorem.
-/

namespace SagnacMirror

noncomputable section

def phaseRate (omega d A B p : ℝ) : ℝ :=
  omega + d + A * Real.sin p + B * Real.cos p

def voltage (a b p : ℝ) : ℝ :=
  a + b * Real.cos p

def voltageRate (omega d A B b p : ℝ) : ℝ :=
  b * (-Real.sin p * phaseRate omega d A B p)

theorem bias_mirror_phase (omega d A B p : ℝ) :
    phaseRate (-omega - 2 * d) d A (-B) (-p) = -phaseRate omega d A B p := by
  simp only [phaseRate, Real.sin_neg, Real.cos_neg]
  ring

theorem bias_mirror_voltage (a b p : ℝ) :
    voltage a b (-p) = voltage a b p := by
  simp only [voltage, Real.cos_neg]

theorem hasDerivAt_voltage (phase : ℝ → ℝ) (t omega d A B a b : ℝ)
    (h : HasDerivAt phase (phaseRate omega d A B (phase t)) t) :
    HasDerivAt (fun s => voltage a b (phase s))
      (voltageRate omega d A B b (phase t)) t := by
  have hc := (Real.hasDerivAt_cos (phase t)).comp t h
  exact (hc.const_mul b).const_add a

theorem voltageRate_difference (omega D A B b p : ℝ) :
    voltageRate omega D A B b p - voltageRate omega (-D) A B b p =
      -2 * D * b * Real.sin p := by
  unfold voltageRate phaseRate
  ring

/-- The hypothesis on the paired phase is furnished by the retraced-arc
argument in the paper. No differentiability at the switching instant is used. -/
theorem matched_voltage_derivatives
    (phase : ℝ → ℝ) (tp tm omega D A B a b vp vm : ℝ)
    (hp : HasDerivAt phase (phaseRate omega D A B (phase tp)) tp)
    (hm : HasDerivAt phase (phaseRate omega (-D) A B (phase tm)) tm)
    (hpair : phase tp = phase tm)
    (hvp : HasDerivAt (fun s => voltage a b (phase s)) vp tp)
    (hvm : HasDerivAt (fun s => voltage a b (phase s)) vm tm) :
    vp - vm = -2 * D * b * Real.sin (phase tp) := by
  have ep := hvp.unique (hasDerivAt_voltage phase tp omega D A B a b hp)
  have em := hvm.unique (hasDerivAt_voltage phase tm omega (-D) A B a b hm)
  rw [ep, em, ← hpair]
  exact voltageRate_difference omega D A B b (phase tp)

def variance (D vp vm : ℝ) : ℝ :=
  (vp - vm)^2 / (4 * D^2)

theorem matched_variance (D a b p vp vm : ℝ) (hD : D ≠ 0)
    (h : vp - vm = -2 * D * b * Real.sin p) :
    variance D vp vm = b^2 - (voltage a b p - a)^2 := by
  unfold variance
  rw [h]
  have hs : D^2 ≠ 0 := pow_ne_zero _ hD
  have hDen : (4 : ℝ) * D^2 ≠ 0 := mul_ne_zero (by norm_num) hs
  apply (div_eq_iff hDen).2
  have he : voltage a b p - a = b * Real.cos p := by
    unfold voltage
    ring
  rw [he]
  linear_combination (4 * D^2 * b^2) * Real.sin_sq_add_cos_sq p

theorem calibration_affine (a b y W : ℝ) (h : W = b^2 - (y - a)^2) :
    W + y^2 = 2 * a * y + (b^2 - a^2) := by
  rw [h]
  ring

/-- Two different matched levels give the offset by the slope
of the affine calibration invariant. -/
theorem offset_formula (a b y1 y2 W1 W2 : ℝ) (hne : y2 ≠ y1)
    (h1 : W1 = b^2 - (y1 - a)^2) (h2 : W2 = b^2 - (y2 - a)^2) :
    ((W2 + y2^2) - (W1 + y1^2)) / (2 * (y2 - y1)) = a := by
  have hn : (2 : ℝ) * (y2 - y1) ≠ 0 :=
    mul_ne_zero (by norm_num) (sub_ne_zero.mpr hne)
  apply (div_eq_iff hn).2
  rw [calibration_affine a b y2 W2 h2, calibration_affine a b y1 W1 h1]
  ring

theorem gain_squared_formula (a b y W : ℝ) (h : W = b^2 - (y - a)^2) :
    b^2 = W + (y - a)^2 := by
  rw [h]
  ring

theorem gain_offset_unique (a b a' b' y1 y2 W1 W2 : ℝ)
    (hb : 0 < b) (hb' : 0 < b') (hne : y2 ≠ y1)
    (h1 : W1 = b^2 - (y1 - a)^2) (h2 : W2 = b^2 - (y2 - a)^2)
    (h1' : W1 = b'^2 - (y1 - a')^2) (h2' : W2 = b'^2 - (y2 - a')^2) :
    a = a' ∧ b = b' := by
  have ha : a = a' :=
    (offset_formula a b y1 y2 W1 W2 hne h1 h2).symm.trans
      (offset_formula a' b' y1 y2 W1 W2 hne h1' h2')
  have hsq : b^2 = b'^2 := by
    calc
      b^2 = W1 + (y1 - a)^2 := gain_squared_formula a b y1 W1 h1
      _ = W1 + (y1 - a')^2 := by rw [ha]
      _ = b'^2 := (gain_squared_formula a' b' y1 W1 h1').symm
  have hf : (b - b') * (b + b') = 0 := by
    linear_combination hsq
  have hsum : b + b' ≠ 0 := ne_of_gt (add_pos hb hb')
  exact ⟨ha, sub_eq_zero.mp ((mul_eq_zero.mp hf).resolve_right hsum)⟩

theorem sine_from_signed_difference (D b p vp vm : ℝ) (hD : D ≠ 0)
    (hb : b ≠ 0) (h : vp - vm = -2 * D * b * Real.sin p) :
    -(vp - vm) / (2 * D * b) = Real.sin p := by
  have hden : (2 : ℝ) * D * b ≠ 0 := mul_ne_zero (mul_ne_zero (by norm_num) hD) hb
  apply (div_eq_iff hden).2
  rw [h]
  ring

/-- Cancel the common linearized RHS at the two visits of the same phase. -/
theorem tangent_slope_zero (omega D A B p slope rhs : ℝ)
    (hD : D ≠ 0)
    (hp : slope * phaseRate omega D A B p = rhs)
    (hm : slope * phaseRate omega (-D) A B p = rhs) :
    slope = 0 := by
  unfold phaseRate at hp hm
  have h : (2 * D) * slope = 0 := by
    linear_combination hp - hm
  exact (mul_eq_zero.mp h).resolve_left (mul_ne_zero (by norm_num) hD)

#print axioms matched_voltage_derivatives
#print axioms matched_variance
#print axioms gain_offset_unique
#print axioms tangent_slope_zero

end
end SagnacMirror
