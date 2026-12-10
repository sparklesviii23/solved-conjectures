import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c f h
  apply Nat.dvd_of_mod_eq_zero
  exact of_decide_eq_true h

#print axioms solution
