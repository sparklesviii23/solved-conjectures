import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b
  exact ⟨Nat.le_max_left _ _, Nat.le_max_right _ _⟩

#print axioms solution
