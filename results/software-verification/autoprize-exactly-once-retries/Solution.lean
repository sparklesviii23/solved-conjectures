import Spec
import Std

theorem solution : Autoprize.Statement := by
  have stable (k w : Nat) : Autoprize.PZ1ClosureFullMsgEos6Run k (true, w) = (true, w) := by
    induction k with
    | zero => rfl
    | succ k ih => exact ih
  intro k w h
  cases k with
  | zero => omega
  | succ k =>
    change (Autoprize.PZ1ClosureFullMsgEos6Run k (true, w + 1)).2 = w + 1
    rw [stable]

#print axioms solution
