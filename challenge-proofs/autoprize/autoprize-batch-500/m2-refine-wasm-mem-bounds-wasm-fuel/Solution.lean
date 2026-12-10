import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro f g h
  unfold PM2RefineWasmMemBounds4StepFuel at h
  split at h
  · rename_i hpos
    have hg : f - 1 = g := Option.some.inj h
    omega
  · contradiction

#print axioms solution
