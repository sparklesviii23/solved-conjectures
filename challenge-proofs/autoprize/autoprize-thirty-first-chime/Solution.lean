import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c f h
  exact Nat.dvd_of_mod_eq_zero (of_decide_eq_true h)

#print axioms solution
