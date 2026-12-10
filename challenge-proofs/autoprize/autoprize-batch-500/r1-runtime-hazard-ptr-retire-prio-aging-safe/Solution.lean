import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro p m _ hp
  unfold PHazardPtrRetire5Age
  split <;> omega

#print axioms solution
