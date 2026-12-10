import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro y t h
  simp [PHlcCausality5Commit, Nat.ne_of_lt h]

#print axioms solution
