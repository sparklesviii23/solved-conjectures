import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro l r s hr hs
  unfold PWalFuzzyCkpt0Append
  omega

#print axioms solution
