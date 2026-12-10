import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro sz
  unfold PTailSampleDeterm4Align
  omega

#print axioms solution
