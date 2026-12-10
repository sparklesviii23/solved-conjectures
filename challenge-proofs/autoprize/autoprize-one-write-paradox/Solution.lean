import Spec
import Std

open Autoprize
private theorem doneFixed (k w : Nat) :
    PZ1ClosureFullRaftFence6Run k (true, w) = (true, w) := by
  induction k with
  | zero => rfl
  | succ k ih => exact ih

theorem solution : Autoprize.Statement := by
  intro k w hk
  cases k with
  | zero => omega
  | succ k =>
    change (PZ1ClosureFullRaftFence6Run k (true, w+1)).2 = w+1
    rw [doneFixed]

#print axioms solution
