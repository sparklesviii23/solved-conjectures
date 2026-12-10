import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b c d h
  unfold PD2CompressBrotliMetablk3AddSym at h
  split at h
  · simp only [Option.some.injEq] at h
    omega
  · contradiction

#print axioms solution
