import Spec
import Std

open Autoprize

private theorem fossil (k w : Nat) : PZ1ClosureFullHaDrain6Run k (true, w) = (true, w) := by
  induction k with
  | zero => rfl
  | succ k ih => exact ih

theorem solution : Autoprize.Statement := by
  intro k w h
  cases k with
  | zero => omega
  | succ k =>
    change (PZ1ClosureFullHaDrain6Run k (true,w+1)).2 = w+1
    rw [fossil]

#print axioms solution
