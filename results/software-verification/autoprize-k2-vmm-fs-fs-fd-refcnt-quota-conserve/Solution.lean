import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro u r q hu
  unfold PK2VmmFsFsFdRefcnt7AllocBlk
  split <;> omega

#print axioms solution
