import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a ha
  simp [PQ1MsgFifoKeyOrder2ToDlq, ha]

#print axioms solution
