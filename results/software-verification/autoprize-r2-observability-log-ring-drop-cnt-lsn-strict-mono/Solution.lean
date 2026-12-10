import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro l a b h₁ h₂
  unfold PLogRingDropCnt0Append
  omega

#print axioms solution
