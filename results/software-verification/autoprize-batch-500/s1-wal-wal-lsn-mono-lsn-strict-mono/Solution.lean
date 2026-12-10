import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro l r s hr hs
  unfold PWalLsnMono0Append
  omega

#print axioms solution
