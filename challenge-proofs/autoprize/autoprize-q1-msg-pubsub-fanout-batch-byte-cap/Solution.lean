import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro cur sz h
  unfold PQ1MsgPubsubFanout9AddMsg
  split <;> assumption

#print axioms solution
