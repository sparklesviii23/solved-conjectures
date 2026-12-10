import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  unfold Statement PBtreeLatchCrab4InFile
  omega

#print axioms solution
