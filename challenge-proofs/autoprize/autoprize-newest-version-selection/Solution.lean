import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro a u b v
  by_cases h : b ≤ a
  · simp [Autoprize.PBloomNoFalseNeg5Resolve, h, Nat.max_eq_left h]
  · have hh : a ≤ b := by omega
    simp [Autoprize.PBloomNoFalseNeg5Resolve, h, Nat.max_eq_right hh]

#print axioms solution
