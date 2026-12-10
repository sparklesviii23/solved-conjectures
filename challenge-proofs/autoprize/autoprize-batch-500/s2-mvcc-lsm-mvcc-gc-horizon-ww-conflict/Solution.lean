import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro snap latest h
  simp [PMvccGcHorizon1CanCommit, Nat.not_le.mpr h]

#print axioms solution
