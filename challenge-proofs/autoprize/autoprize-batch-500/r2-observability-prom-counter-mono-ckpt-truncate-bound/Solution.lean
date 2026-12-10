import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r s
  exact ⟨Nat.min_le_left _ _, Nat.min_le_right _ _⟩

#print axioms solution
