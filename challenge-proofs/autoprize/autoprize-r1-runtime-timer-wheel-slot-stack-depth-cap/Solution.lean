import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro u f u₂ h
  by_cases hcap : u + f ≤ 4096 <;> simp [PTimerWheelSlot7AllocFrame, hcap] at h <;> omega

#print axioms solution
