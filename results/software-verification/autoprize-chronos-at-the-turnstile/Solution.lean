import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro now due h
  exact decide_eq_false (Nat.not_le_of_lt h)

#print axioms solution
