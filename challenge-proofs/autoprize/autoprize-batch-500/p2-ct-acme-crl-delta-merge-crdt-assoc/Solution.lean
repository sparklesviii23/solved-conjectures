import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b c
  unfold PCrlDeltaMerge7Join
  omega

#print axioms solution
