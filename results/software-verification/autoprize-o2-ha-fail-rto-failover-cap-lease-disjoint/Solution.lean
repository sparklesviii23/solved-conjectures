import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro oldExp skew newStart h
  omega

#print axioms solution
