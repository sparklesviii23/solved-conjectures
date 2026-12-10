import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r ord cap
  unfold PPrioAgingPos1Push
  split <;> (try dsimp only) <;> omega

#print axioms solution
