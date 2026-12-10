import Spec
import Std

open Autoprize
private theorem step (u : Nat) (op : Bool) (h : u ≤ 512) :
    PLsmMemtableFreeze7Put u op ≤ 512 := by
  cases op with
  | false => exact Nat.le_trans (Nat.sub_le ..) h
  | true => exact Nat.min_le_right ..

theorem solution : Autoprize.Statement := by
  intro ops
  induction ops with
  | nil => intro u h; exact h
  | cons op os ih =>
    intro u h
    exact ih _ (step u op h)

#print axioms solution
