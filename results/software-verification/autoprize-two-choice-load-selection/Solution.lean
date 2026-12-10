import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro x y
  change min x y ≤ x ∧ min x y ≤ y ∧ (min x y = x ∨ min x y = y)
  constructor
  · exact Nat.min_le_left x y
  constructor
  · exact Nat.min_le_right x y
  rcases Nat.le_total x y with h | h
  · exact Or.inl (Nat.min_eq_left h)
  · exact Or.inr (Nat.min_eq_right h)

#print axioms solution
