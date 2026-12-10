import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  unfold Statement PCuckooEvictBound4InFile
  omega

#print axioms solution
