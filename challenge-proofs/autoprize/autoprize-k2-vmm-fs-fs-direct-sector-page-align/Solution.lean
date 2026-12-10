import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  unfold Autoprize.Statement PK2VmmFsFsDirectSector1AlignUp
  intro a
  constructor
  · omega
  · simp

#print axioms solution
