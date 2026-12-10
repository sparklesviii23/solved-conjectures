import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r m ok
  have h : m < r := of_decide_eq_true ok
  omega

#print axioms solution
