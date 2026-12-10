import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro h c leo hle
  exact ⟨Nat.le_min.mpr ⟨Nat.le_max_left h c,hle⟩,Nat.min_le_right ..⟩

#print axioms solution
