import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  unfold Statement PLsmSeqnoNewest4InFile
  omega

#print axioms solution
