import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro n
  unfold PHdrHistMono4Align
  omega

#print axioms solution
