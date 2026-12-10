import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro l r s hr hs
  unfold PWalDoublewriteBuf0Append
  omega

#print axioms solution
