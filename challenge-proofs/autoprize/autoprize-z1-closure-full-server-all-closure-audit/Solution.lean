import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro reqs
  induction reqs with
  | nil => intro s h; exact h
  | cons b bs ih =>
    intro s h
    change (PZ1ClosureFullServerAll9Run (PZ1ClosureFullServerAll9Step s b) bs).muts ≤ (PZ1ClosureFullServerAll9Run (PZ1ClosureFullServerAll9Step s b) bs).audits
    apply ih
    cases b with
    | false => exact h
    | true => exact Nat.succ_le_succ h

#print axioms solution
