import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  unfold Statement PBtreeMergeBal4InFile
  omega

#print axioms solution
