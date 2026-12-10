import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro x y
  unfold PShutdownDeadline3ApplyRec
  omega

#print axioms solution
