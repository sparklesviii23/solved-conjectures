import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro n h
  exact decide_eq_true h

#print axioms solution
