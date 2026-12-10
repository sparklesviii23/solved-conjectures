import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro l f a q guard
  exact of_decide_eq_true guard

#print axioms solution
