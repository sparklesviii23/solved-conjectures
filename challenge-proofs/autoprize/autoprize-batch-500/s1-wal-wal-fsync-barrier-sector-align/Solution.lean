import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro sz
  unfold PWalFsyncBarrier4Align
  constructor <;> omega

#print axioms solution
