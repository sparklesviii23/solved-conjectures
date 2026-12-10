import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro prio maxPrio hm hp
  unfold PEbpfRingbufResv5Age
  split <;> omega

#print axioms solution
