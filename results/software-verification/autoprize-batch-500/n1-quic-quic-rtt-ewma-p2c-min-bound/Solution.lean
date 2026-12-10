import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro l1 l2
  unfold PQuicRttEwma7Pick
  omega

#print axioms solution
