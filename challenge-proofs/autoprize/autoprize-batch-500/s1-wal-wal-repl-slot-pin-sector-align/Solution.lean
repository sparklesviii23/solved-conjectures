import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro sz
  unfold PWalReplSlotPin4Align
  constructor <;> omega

#print axioms solution
