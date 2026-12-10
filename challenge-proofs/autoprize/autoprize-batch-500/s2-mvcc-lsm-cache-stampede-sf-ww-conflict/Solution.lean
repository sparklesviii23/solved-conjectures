import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro snap latest h
  simp [PCacheStampedeSf1CanCommit, Nat.not_le.mpr h]

#print axioms solution
