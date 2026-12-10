import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  unfold Statement PMvccVisPred4InFile
  omega

#print axioms solution
