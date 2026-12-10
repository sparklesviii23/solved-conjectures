import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro g r
  exact ⟨Nat.le_max_left .., Nat.le_max_right ..⟩

#print axioms solution
