import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r ho
  unfold PEbpfRingbufResv2Pop
  split <;> (try dsimp only) <;> omega

#print axioms solution
