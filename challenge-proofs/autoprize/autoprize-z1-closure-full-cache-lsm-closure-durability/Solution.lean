import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro l f a q h
  exact of_decide_eq_true h

#print axioms solution
