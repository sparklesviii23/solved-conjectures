import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro prio maxPrio hm hp
  unfold PEbpfStack512b5Age
  split <;> omega

#print axioms solution
