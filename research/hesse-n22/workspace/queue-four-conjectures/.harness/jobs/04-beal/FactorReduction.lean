import Mathlib

namespace FactorReduction

def quotientSum (u v n : ℕ) : ℕ :=
  ∑ i ∈ Finset.range n, u^i * v^(n-1-i)

theorem factor_gcd {u v : ℕ} (h : v ≤ u) (cop : u.Coprime v) (n : ℕ) :
    (quotientSum u v n).gcd (u-v) = n.gcd (u-v) := by
  have congr : quotientSum u v n ≡ n * v^(n-1) [MOD u-v] := by
    calc
      quotientSum u v n ≡ ∑ _i ∈ Finset.range n, v^(n-1) [MOD u-v] := by
        apply Nat.ModEq.sum
        intro i hi
        have hil := Finset.mem_range.mp hi
        have e : i + (n-1-i) = n-1 := by omega
        simpa only [← pow_add, e] using
          (((Nat.modEq_sub h).pow i).mul_right (v^(n-1-i)))
      _ = _ := by simp
  have cv := ((Nat.coprime_sub_self_left h).mpr cop).symm
  exact congr.gcd_eq.trans ((cv.pow_left (n-1)).gcd_mul_right_cancel n)

theorem exceptional_valuation {u v p : ℕ} (h : v < u) (cop : u.Coprime v)
    (hp : p.Prime) (odd : Odd p) (hd : p ∣ u-v) :
    padicValNat p (quotientSum u v p) = 1 := by
  let : Fact p.Prime := ⟨hp⟩
  have hu : ¬ p ∣ u := by
    intro pu
    have pv : p ∣ v := (Nat.dvd_add_iff_left hd).mpr (by simpa [Nat.add_sub_of_le h.le] using pu)
    exact Nat.not_coprime_of_dvd_of_dvd hp.one_lt pu pv cop
  have identity : quotientSum u v p * (u-v) = u^p-v^p := geom_sum₂_mul_of_ge h.le p
  have nz := Nat.sub_ne_zero_of_lt (Nat.pow_lt_pow_left h hp.ne_zero)
  have nq : quotientSum u v p ≠ 0 := by
    intro hq
    rw [← identity, hq, zero_mul] at nz
    exact nz rfl
  have e := padicValNat.pow_sub_pow odd h hd hu hp.ne_zero
  rw [← identity, padicValNat.mul nq (Nat.sub_ne_zero_of_lt h), padicValNat.self hp.one_lt] at e
  omega

/-- A primitive prime of the cubic difference can occur with multiplicity five. -/
theorem fifth_power_quotient :
    Nat.Coprime 543 116 ∧ quotientSum 543 116 3 = 13^5 ∧
    543 - 116 = (7:ℕ)*61 ∧ Nat.Prime 13 ∧ ¬ 13 ∣ (543-116 : ℕ) := by decide

theorem twisted_fifth_power_quotient :
    Nat.Coprime 775 427 ∧ quotientSum 775 427 3 = 3 * 13^5 ∧
    775 - 427 = (3:ℕ)*116 ∧ ¬ 3 ∣ (116:ℕ) := by decide

end FactorReduction

#print axioms FactorReduction.factor_gcd
#print axioms FactorReduction.exceptional_valuation
#print axioms FactorReduction.fifth_power_quotient
#print axioms FactorReduction.twisted_fifth_power_quotient
