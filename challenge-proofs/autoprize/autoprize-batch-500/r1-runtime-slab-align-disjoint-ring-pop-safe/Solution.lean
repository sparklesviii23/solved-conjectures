import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r ord
  unfold PSlabAlignDisjoint2Pop
  split <;> (try dsimp only) <;> omega

#print axioms solution
