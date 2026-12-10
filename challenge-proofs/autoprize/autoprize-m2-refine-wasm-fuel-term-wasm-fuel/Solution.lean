import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro f f' h
  unfold PM2RefineWasmFuelTerm4StepFuel at h
  split at h
  · injection h with he
    omega
  · contradiction

#print axioms solution
