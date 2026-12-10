import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro d e h
  unfold PK2VmmFsFsSymlinkDepth5Follow at h
  split at h
  · simp only [Option.some.injEq] at h
    omega
  · contradiction

#print axioms solution
