import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro s
  exact ⟨rfl, Nat.le_max_right ..⟩

#print axioms solution
