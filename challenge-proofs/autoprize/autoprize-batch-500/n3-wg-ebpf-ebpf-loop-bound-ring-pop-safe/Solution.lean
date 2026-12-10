import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r ho
  unfold PEbpfLoopBound2Pop
  split <;> (try dsimp only) <;> omega

#print axioms solution
