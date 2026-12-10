import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro cur cap h
  unfold PEcmp5tupleHash5Backoff
  omega

#print axioms solution
