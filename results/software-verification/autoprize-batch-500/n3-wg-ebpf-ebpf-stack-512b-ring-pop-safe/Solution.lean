import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r ho
  unfold PEbpfStack512b2Pop
  split <;> (try dsimp only) <;> omega

#print axioms solution
