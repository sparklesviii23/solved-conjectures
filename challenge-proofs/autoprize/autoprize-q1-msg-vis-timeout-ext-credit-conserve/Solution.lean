import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro f
  unfold PQ1MsgVisTimeoutExt4Dispatch
  split <;> simp_all <;> omega

#print axioms solution
