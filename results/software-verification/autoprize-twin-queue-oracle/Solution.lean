import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b
  refine ⟨Nat.min_le_left ..,Nat.min_le_right ..,?_⟩
  rcases Nat.le_total a b with h | h
  · exact Or.inl (Nat.min_eq_left h)
  · exact Or.inr (Nat.min_eq_right h)

#print axioms solution
