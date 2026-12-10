import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro ops
  induction ops with
  | nil => intro sz h; exact h
  | cons op ops ih =>
    intro sz h
    apply ih
    cases op with
    | false => exact Nat.le_trans (Nat.sub_le ..) h
    | true => exact Nat.min_le_right ..

#print axioms solution
