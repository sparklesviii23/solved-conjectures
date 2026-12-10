import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro w
  exact Nat.sub_add_cancel (Nat.min_le_right w 100)

#print axioms solution
