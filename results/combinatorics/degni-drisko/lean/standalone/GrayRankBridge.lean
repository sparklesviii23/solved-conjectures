import Lean

/-! The rank-to-one-bit component of the all-length Gray-necklace argument. -/

namespace DegniDriskoAudit

def gray (r : Nat) : Nat := r ^^^ (r >>> 1)

theorem gray_xor (r s : Nat) : gray r ^^^ gray s = gray (r ^^^ s) := by
  apply Nat.eq_of_testBit_eq
  intro i
  simp only [gray, Nat.testBit_xor, Nat.testBit_shiftRight]
  cases r.testBit i <;> cases s.testBit i <;>
    cases r.testBit (1 + i) <;> cases s.testBit (1 + i) <;> rfl

theorem gray_low_ones (k : Nat) : gray (2 ^ (k + 1) - 1) = 2 ^ k := by
  apply Nat.eq_of_testBit_eq
  intro i
  simp only [gray, Nat.testBit_xor, Nat.testBit_shiftRight,
    Nat.testBit_two_pow_sub_one, Nat.testBit_two_pow]
  by_cases h₁ : i < k
  · have h₂ : i < k + 1 := by omega
    have h₃ : 1 + i < k + 1 := by omega
    have h₄ : k ≠ i := by omega
    simp [h₂, h₃, h₄]
  · by_cases h₂ : i = k
    · subst i
      have h₃ : k < k + 1 := by omega
      have h₄ : ¬ 1 + k < k + 1 := by omega
      simp [h₃, h₄]
    · have h₃ : ¬ i < k + 1 := by omega
      have h₄ : ¬ 1 + i < k + 1 := by omega
      have h₅ : k ≠ i := by omega
      simp [h₃, h₄, h₅]

theorem one_bit_of_rank_reflection (r s k : Nat)
    (h : r ^^^ s = 2 ^ (k + 1) - 1) :
    ∀ i : Nat, (gray r).testBit i ≠ (gray s).testBit i ↔ i = k := by
  have hg : gray r ^^^ gray s = 2 ^ k := by
    rw [gray_xor, h, gray_low_ones]
  intro i
  have hb := congrArg (fun x : Nat => x.testBit i) hg
  simp only [Nat.testBit_xor, Nat.testBit_two_pow] at hb
  by_cases hki : k = i
  · subst i
    simp only [decide_true] at hb
    simp only [iff_true]
    cases hr : (gray r).testBit k <;> cases hs : (gray s).testBit k <;>
      simp [hr, hs] at hb ⊢
  · have hik : i ≠ k := fun h => hki h.symm
    simp only [hki, decide_false] at hb
    simp only [hik, iff_false]
    cases hr : (gray r).testBit i <;> cases hs : (gray s).testBit i <;>
      simp [hr, hs] at hb ⊢

#print axioms DegniDriskoAudit.one_bit_of_rank_reflection
end DegniDriskoAudit
