import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro y t h
  simp [PCtOperatorDiversity5Commit, Nat.ne_of_lt h]

#print axioms solution
