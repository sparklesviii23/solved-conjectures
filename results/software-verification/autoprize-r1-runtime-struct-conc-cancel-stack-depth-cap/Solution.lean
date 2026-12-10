import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro u f u₂ h
  by_cases hcap : u + f ≤ 256 <;> simp [PStructConcCancel7AllocFrame, hcap] at h <;> omega

#print axioms solution
