import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r ho
  unfold PEbpfRegTnumRange2Pop
  split <;> (try dsimp only) <;> omega

#print axioms solution
