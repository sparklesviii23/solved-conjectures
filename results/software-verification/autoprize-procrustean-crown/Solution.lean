import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro d lo hi h
  exact ⟨Nat.le_min.mpr ⟨h, Nat.le_max_left _ _⟩, Nat.min_le_left ..⟩

#print axioms solution
