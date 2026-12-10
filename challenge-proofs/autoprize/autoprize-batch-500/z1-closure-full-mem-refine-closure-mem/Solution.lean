import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro q₁ q₂ q₃ q₄ cap h₁ h₂ h₃ h₄
  unfold PZ1ClosureFullMemRefine2TotalRam
  omega

#print axioms solution
