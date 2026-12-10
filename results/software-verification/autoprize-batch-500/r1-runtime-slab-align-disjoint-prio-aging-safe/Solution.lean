import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro p m _ hp
  unfold PSlabAlignDisjoint5Age
  split <;> omega

#print axioms solution
