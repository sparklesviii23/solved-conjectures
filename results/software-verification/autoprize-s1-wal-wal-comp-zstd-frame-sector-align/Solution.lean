import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  unfold Autoprize.Statement PWalCompZstdFrame4Align
  intro a
  constructor
  · omega
  · simp

#print axioms solution
