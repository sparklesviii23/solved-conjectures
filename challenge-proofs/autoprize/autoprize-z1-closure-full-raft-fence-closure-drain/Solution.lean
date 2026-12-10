import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro s
  exact ⟨rfl, rfl, Nat.le_max_right _ _⟩

#print axioms solution
