import Spec
import Std

open Autoprize

private theorem exactBalance (cells failed : Nat) (h : failed ≤ cells) :
    PO2HaFailCellBlastRad8Healthy cells failed + failed = cells :=
  Nat.sub_add_cancel h

theorem solution : Autoprize.Statement := by
  intro k hk
  exact exactBalance k 1 hk

#print axioms solution
