import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro h c leo hle
  dsimp [PQ1MsgAckQuorumIsr1AdvHwm]
  omega

#print axioms solution
