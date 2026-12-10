import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r s
  exact ⟨Nat.min_le_left .., Nat.min_le_right ..⟩

#print axioms solution
