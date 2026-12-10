import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro k w hk
  have fixed (n v : Nat) : PZ1ClosureFullCacheLsm6Run n (true, v) = (true, v) := by
    induction n with
    | zero => rfl
    | succ n ih => exact ih
  cases k with
  | zero => omega
  | succ k =>
    change (PZ1ClosureFullCacheLsm6Run k (true, w+1)).2 = w+1
    rw [fixed]

#print axioms solution
