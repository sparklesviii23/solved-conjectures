import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro sz
  unfold PWalCrc32cFrame4Align
  constructor <;> omega

#print axioms solution
