import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro sz
  unfold PWalFuzzyCkpt4Align
  constructor <;> omega

#print axioms solution
