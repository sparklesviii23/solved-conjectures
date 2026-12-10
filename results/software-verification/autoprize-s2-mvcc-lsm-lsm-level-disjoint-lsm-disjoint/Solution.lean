import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  unfold Autoprize.Statement PLsmLevelDisjoint4InFile
  omega

#print axioms solution
