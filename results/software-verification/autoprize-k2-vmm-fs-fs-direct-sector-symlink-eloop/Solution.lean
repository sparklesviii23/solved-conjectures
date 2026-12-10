import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro d d' h
  unfold PK2VmmFsFsDirectSector5Follow at h
  split at h
  · simp only [Option.some.injEq] at h
    omega
  · contradiction

#print axioms solution
