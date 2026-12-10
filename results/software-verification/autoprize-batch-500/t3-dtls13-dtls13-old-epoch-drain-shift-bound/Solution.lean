import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro h s hs
  simp [PDtls13OldEpochDrain2Shift, hs]
  omega

#print axioms solution
