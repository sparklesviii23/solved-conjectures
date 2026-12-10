import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro cur inc nxt h
  unfold PQuicMaxStreamData1UpdateWin at h
  split at h
  · simp only [Option.some.injEq] at h
    omega
  · contradiction

#print axioms solution
