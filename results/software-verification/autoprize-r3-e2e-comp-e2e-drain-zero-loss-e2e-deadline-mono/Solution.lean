import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro b h₁ h₂ h₃
  unfold PE2eDrainZeroLoss3Rem
  omega

#print axioms solution
