import Spec
import Std

open Autoprize

private theorem done_fixed (k w : Nat) : PZ1ClosureFullSmugProxy6Run k (true, w) = (true, w) := by
  induction k with
  | zero => rfl
  | succ k ih => exact ih

theorem solution : Autoprize.Statement := by
  intro k w hk
  cases k with
  | zero => omega
  | succ k =>
    change (PZ1ClosureFullSmugProxy6Run k (true, w + 1)).2 = w + 1
    rw [done_fixed]

#print axioms solution
