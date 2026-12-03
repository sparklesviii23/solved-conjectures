import Mathlib

/-!
For odd positive A,C, the special case studied here is A⁵ + 2ʰ = C³.
The quartic exclusion invokes Theorem 1.1 of S. Siksek and M. Stoll,
https://doi.org/10.1112/blms/bdr086. Its classification is an explicit
input to remove_quartics. The change of variables and denominator balance
are independent of that theorem.
-/

namespace BealDyadicBranch

/-- If two positive odd numerators are over positive powers of two, equality
on v³ = u⁵ + 2 forces the denominator exponents to have ratio 3 to 5. -/
private theorem odd_times_pow_ne_even {a b : ℕ} (ha : Odd a) (k : ℕ) :
    a ≠ b * 2 ^ (k + 1) := by
  obtain ⟨i, hi⟩ := ha
  rw [pow_succ, ← Nat.mul_assoc]
  omega

theorem denominator_balance {a c r s : ℕ} (ha : Odd a) (hc : Odd c)
    (he : c ^ 3 * 2 ^ (5*r) =
      a ^ 5 * 2 ^ (3*s) + 2 * 2 ^ (3*s) * 2 ^ (5*r)) :
    ∃ j : ℕ, r = 3*j ∧ s = 5*j := by
  have bal : 5*r = 3*s := by
    rcases lt_trichotomy (5*r) (3*s) with h | h | h
    · obtain ⟨k, hk⟩ : ∃ k, 3*s = 5*r + (k+1) := ⟨3*s - 5*r - 1, by omega⟩
      have step : c ^ 3 * 2 ^ (5*r) =
          ((a^5 + 2 * 2^(5*r)) * 2^(k+1)) * 2^(5*r) := by
        calc
          _ = _ := he
          _ = _ := by rw [hk, pow_add]; ring
      exact False.elim (odd_times_pow_ne_even (hc.pow (n := 3)) k
        (Nat.eq_of_mul_eq_mul_right (by positivity) step))
    · exact h
    · obtain ⟨k, hk⟩ : ∃ k, 5*r = 3*s + (k+1) := ⟨5*r - 3*s - 1, by omega⟩
      have step : (c^3 * 2^(k+1)) * 2^(3*s) =
          (a^5 + 2 * 2^(5*r)) * 2^(3*s) := by
        calc
          _ = c^3 * 2^(5*r) := by rw [hk, pow_add]; ring
          _ = _ := he
          _ = _ := by ring
      have oddSum : Odd (a^5 + 2 * 2^(5*r)) := (ha.pow (n := 5)).add_even (even_two_mul _)
      exact False.elim (odd_times_pow_ne_even oddSum k
        (Nat.eq_of_mul_eq_mul_right (by positivity) step).symm)
  exact ⟨r / 3, by omega, by omega⟩

/-- Exact change of variables on the surviving exponent class. -/
theorem dyadic_curve_iff (a c j : ℕ) :
    ((c : ℚ) / 2^(5*j))^3 = ((a : ℚ) / 2^(3*j))^5 + 2 ↔
      a^5 + 2^(15*j + 1) = c^3 := by
  have hc : (2^(5*j) : ℚ)^3 = 2^(15*j) := by rw [← pow_mul]; congr 1; omega
  have ha : (2^(3*j) : ℚ)^5 = 2^(15*j) := by rw [← pow_mul]; congr 1; omega
  rw [div_pow, div_pow, hc, ha]
  have h : (2^(15*j) : ℚ) ≠ 0 := by positivity
  rw [div_eq_iff h, add_mul, div_mul_cancel₀ _ h]
  rw [eq_comm]
  simp only [pow_succ]
  exact_mod_cast (show (a^5 + 2 * 2^(15*j) = c^3) ↔ (a^5 + 2^(15*j) * 2 = c^3) by rw [Nat.mul_comm 2])

/-- The positive-base consequence of Siksek–Stoll, Theorem 1.1, is supplied
as a hypothesis. In that theorem take the primitive triple (-c,b,a). -/
theorem remove_quartics
    (no345 : ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c → c.Coprime b →
        a^5 + b^4 ≠ c^3)
    {a c h : ℕ} (ha : Odd a) (hc : Odd c) (h4 : 4 ∣ h) :
    a^5 + 2^h ≠ c^3 := by
  obtain ⟨k, rfl⟩ := h4
  have posa : 0 < a := by obtain ⟨i, hi⟩ := ha; omega
  have posc : 0 < c := by obtain ⟨i, hi⟩ := hc; omega
  simpa only [← pow_mul, Nat.mul_comm k 4] using no345 a (2^k) c posa
    (by positivity) posc (hc.coprime_two_right.pow_right k)

theorem residual_classes {h : ℕ} (h15 : h % 15 = 1) (h4 : ¬ 4 ∣ h) :
    h % 60 = 1 ∨ h % 60 = 31 ∨ h % 60 = 46 := by omega

end BealDyadicBranch
