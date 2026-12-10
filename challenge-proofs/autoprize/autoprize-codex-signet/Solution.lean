import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b h
  exact decide_eq_false h

#print axioms solution
