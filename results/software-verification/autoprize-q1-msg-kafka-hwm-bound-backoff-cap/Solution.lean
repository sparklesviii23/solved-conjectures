import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro d hd
  dsimp [PQ1MsgKafkaHwmBound6NextDelay]
  omega

#print axioms solution
