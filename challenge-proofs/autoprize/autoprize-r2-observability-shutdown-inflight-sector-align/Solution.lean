import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro sz
  unfold PShutdownInflight4Align
  omega

#print axioms solution
