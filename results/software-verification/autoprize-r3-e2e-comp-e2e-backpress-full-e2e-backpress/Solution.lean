import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b c m h₁ h₂ h₃
  unfold PE2eBackpressFull2TotalMem
  omega

#print axioms solution
