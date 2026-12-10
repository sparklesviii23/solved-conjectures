import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro cur cap h
  exact ⟨Nat.le_min.mpr ⟨by omega, h⟩, Nat.min_le_right _ _⟩

#print axioms solution
