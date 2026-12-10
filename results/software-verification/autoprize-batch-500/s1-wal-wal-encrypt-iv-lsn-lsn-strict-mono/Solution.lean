import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro l r s hr hs
  unfold PWalEncryptIvLsn0Append
  omega

#print axioms solution
