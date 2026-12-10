import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro og ng a m guard
  exact of_decide_eq_true guard

#print axioms solution
