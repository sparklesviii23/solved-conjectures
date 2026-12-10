import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro sz
  unfold PWal2pcPrepare4Align
  constructor <;> omega

#print axioms solution
