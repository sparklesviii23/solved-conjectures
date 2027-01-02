import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-!
Numerical part of Uniform.md. The geometry supplies the divisibility and
intersection bounds. No claim about cohomology is encoded as an axiom.
-/
namespace TateBridge.Uniform

theorem cost_second {a b d q : ℤ}
    (divB : q^5 ∣ b) (hb : b ≠ 0)
    (hA : 18 * |4*a-2*b| ≤ d) (hB : 18 * |4*b-2*a| ≤ d) :
    36*q^5 ≤ d := by
  have bound : q^5 ≤ |b| := Int.le_of_dvd (abs_pos.mpr hb) (by
      rcases le_total 0 b with u | u
      · rw [abs_of_nonneg u]; exact divB
      · rw [abs_of_nonpos u]; exact dvd_neg.mpr divB)
  have h₁ := le_abs_self (4*a-2*b)
  have h₂ := le_abs_self (4*b-2*a)
  have h₃ := neg_le_abs (4*a-2*b)
  have h₄ := neg_le_abs (4*b-2*a)
  rcases le_total 0 b with h | h
  · rw [abs_of_nonneg h] at bound
    linarith
  · rw [abs_of_nonpos h] at bound
    linarith

theorem cost_first {a b d q : ℤ} (hq : 5 ≤ q)
    (divA : q^3 ∣ a) (divB : q^5 ∣ b) (hit : 4*a-2*b ≠ 0)
    (hA : 18 * |4*a-2*b| ≤ d) (hB : 18 * |4*b-2*a| ≤ d) :
    72*q^3 ≤ d := by
  by_cases hb : b = 0
  · subst b
    have ha : a ≠ 0 := by intro h; apply hit; rw [h]; norm_num
    have bound : q^3 ≤ |a| := Int.le_of_dvd (abs_pos.mpr ha) (by
      rcases le_total 0 a with u | u
      · rw [abs_of_nonneg u]; exact divA
      · rw [abs_of_nonpos u]; exact dvd_neg.mpr divA)
    rw [mul_zero, sub_zero, abs_mul, abs_of_nonneg (by decide : (0:ℤ) ≤ 4)] at hA
    linarith
  · have h2 : 2 ≤ q^2 := by nlinarith
    have h3 : 0 ≤ q^3 := by positivity
    have h5 := mul_le_mul_of_nonneg_left h2 h3
    linarith [cost_second divB hb hA hB]

theorem midpoint_degree (q : ℤ) :
    18 * (2*q^2) * (2*q) = 72*q^3 := by ring

theorem slow_direction (a b : ℤ) :
    (4*a-2*b) + 2*(4*b-2*a) = 6*b := by ring

/-- The lower bound exceeds any proposed integer ceiling. -/
theorem escapes (ceiling : ℕ) :
    ∃ n : ℕ, 1 ≤ n ∧ ceiling < 72*((5:ℕ)^n)^3 := by
  refine ⟨ceiling + 1, by omega, ?_⟩
  have e : ceiling+1 < (5:ℕ)^(ceiling+1) := Nat.lt_pow_self (by decide)
  set q := (5:ℕ)^(ceiling+1)
  have h : q ≤ q^3 := by simpa using Nat.pow_le_pow_right (by omega : 0 < q) (by decide : 1 ≤ 3)
  omega

/-- A base-Q digit below Q can be recovered uniquely. -/
private theorem unpack {q a b x y : ℕ} (ha : a < q) (hb : b < q)
    (he : a + q*x = b + q*y) : a = b ∧ x = y := by
  have h := congrArg (· % q) he
  simp only [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hb] at h
  subst b
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_left (by omega : 0 < q) (Nat.add_left_cancel he)⟩

/-- Different bounded monomials stay different after the spaced
    Frobenius substitution with exponents (1,Q²,Q³,Q⁴). -/
theorem separated {q a b c d e f g h : ℕ}
    (ha : a < q) (hb : b < q) (hc : c < q)
    (he : e < q) (hf : f < q) (hg : g < q)
    (same : a+b*q^2+c*q^3+d*q^4 = e+f*q^2+g*q^3+h*q^4) :
    a = e ∧ b = f ∧ c = g ∧ d = h := by
  have eq : a+q*(q*(b+q*(c+q*d))) = e+q*(q*(f+q*(g+q*h))) := by
    calc
      _ = a+b*q^2+c*q^3+d*q^4 := by ring
      _ = _ := same
      _ = _ := by ring
  obtain ⟨h1,h2⟩ := unpack ha he eq
  obtain ⟨h3,h4⟩ := unpack hb hf (Nat.eq_of_mul_eq_mul_left (by omega : 0 < q) h2)
  exact ⟨h1,h3,unpack hc hg h4⟩

#print axioms cost_second
#print axioms cost_first
#print axioms midpoint_degree
#print axioms slow_direction
#print axioms escapes
#print axioms separated
end TateBridge.Uniform
