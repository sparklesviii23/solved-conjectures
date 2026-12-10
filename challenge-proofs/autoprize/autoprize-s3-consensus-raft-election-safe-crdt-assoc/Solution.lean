import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b c
  simp [PRaftElectionSafe7Join, Nat.max_assoc]

#print axioms solution
