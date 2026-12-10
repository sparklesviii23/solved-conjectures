import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro y t h
  apply decide_eq_false
  intro ok
  exact (Nat.ne_of_lt h) ok.1

#print axioms solution
