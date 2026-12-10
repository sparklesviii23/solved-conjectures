import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro d h
  change d ≤ min (d*2) 3600 ∧ min (d*2) 3600 ≤ 3600
  exact ⟨Nat.le_min.mpr ⟨by omega,h⟩, Nat.min_le_right ..⟩

#print axioms solution
