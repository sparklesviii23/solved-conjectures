import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b c
  unfold PCtOperatorDiversity7Join
  omega

#print axioms solution
