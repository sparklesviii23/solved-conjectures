import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro used frame nxt h
  unfold PEbpfRegTnumRange7AllocFrame at h
  split at h
  · simp only [Option.some.injEq] at h
    omega
  · contradiction

#print axioms solution
