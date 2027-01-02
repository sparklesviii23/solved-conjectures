import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.CharP.Basic

/-! No common projective zero of the six explicit partial derivatives
    over ANY field of characteristic 31, including its algebraic closure. -/
namespace TateBridge.Sextic
variable {K : Type*} [Field K] [CharP K 31]

private theorem root_list {u : K} (hu : u * (6*u^5 - 1) = 0) :
    u = 0 ∨ u = 3 ∨ u = 6 ∨ u = 12 ∨ u = 17 ∨ u = 24 := by
  have hp : (31 : K) = 0 := by exact_mod_cast CharP.cast_eq_zero K 31
  have h : (6:K)*(u*((u-3)*((u-6)*((u-12)*((u-17)*(u-24)))))) = 0 := by
    linear_combination hu + (-17057*u+11664*u^2-2700*u^3+270*u^4-12*u^5)*hp
  have h6 : (6:K) ≠ 0 := (CharP.cast_eq_zero_iff K 31 _).not.mpr (by decide)
  simpa only [mul_eq_zero, sub_eq_zero, h6, false_or] using h

set_option maxHeartbeats 1500000 in
private theorem impossible {u v s : K} (hu : u * (6*u^5 - 1) = 0)
    (hv : v * (6*v^5 - 1) = 0) (hs : 5*s^4+1 = 0) (h : 25*(u+v) = 24*s) : False := by
  have he : 5*(25*(u+v))^4 + 24^4 = 0 := by
    rw [h]
    linear_combination 24^4 * hs
  rcases root_list hu with rfl|rfl|rfl|rfl|rfl|rfl <;>
    rcases root_list hv with rfl|rfl|rfl|rfl|rfl|rfl <;>
    norm_num at he <;> revert he <;>
    exact (CharP.cast_eq_zero_iff K 31 _).not.mpr (by decide)

private theorem side {a c u : K} (ha : 5*u*a^4 = 0) (hu : a^5-c^5+6*u^5 = 0) :
    u * (6*u^5-c^5) = 0 := by
  have h5 : (5:K) ≠ 0 := (CharP.cast_eq_zero_iff K 31 _).not.mpr (by decide)
  have h := (mul_eq_zero.mp (show 5*(u*a^4) = 0 by rw [← mul_assoc]; exact ha)).resolve_left h5
  linear_combination u*hu - a*h

theorem gradient_zero (a b c u v s : K)
    (ha : 5*u*a^4 = 0) (hb : 5*v*b^4 = 0)
    (hc : -5*(u+v)*c^4 + s^5 + 5*s*c^4 = 0)
    (hu : a^5-c^5+6*u^5 = 0) (hv : b^5-c^5+6*v^5 = 0)
    (hs : 5*s^4*c+c^5 = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ u = 0 ∧ v = 0 ∧ s = 0 := by
  have h6 : (6:K) ≠ 0 := (CharP.cast_eq_zero_iff K 31 _).not.mpr (by decide)
  have h1 := side ha hu
  have h2 := side hb hv
  by_cases z : c = 0
  · subst c
    simp [h6] at h1 h2
    subst u
    subst v
    simp at hu hv hc
    exact ⟨hu, hv, rfl, rfl, rfl, hc⟩
  have divide (x : K) (hx : x*(6*x^5-c^5) = 0) : x/c * (6*(x/c)^5-1) = 0 := by
    rw [div_pow, ← mul_div_assoc, div_sub_one (pow_ne_zero 5 z), div_mul_div_comm, hx, zero_div]
  have h3 : 5*s^4+c^4 = 0 := by
    apply (mul_eq_zero.mp (show c*(5*s^4+c^4) = 0 by linear_combination hs)).resolve_left z
  have h4 : 25*(u+v) = 24*s := by
    apply sub_eq_zero.mp
    apply (mul_eq_zero.mp (show c^5*(25*(u+v)-24*s) = 0 by
      linear_combination -5*c*hc + s*hs)).resolve_left (pow_ne_zero 5 z)
  exfalso
  apply impossible (s := s/c) (divide u h1) (divide v h2)
  · rw [div_pow, ← mul_div_assoc, div_add_one (pow_ne_zero 4 z), h3, zero_div]
  · rw [← add_div, ← mul_div_assoc, ← mul_div_assoc, h4]

#print axioms gradient_zero
end TateBridge.Sextic
