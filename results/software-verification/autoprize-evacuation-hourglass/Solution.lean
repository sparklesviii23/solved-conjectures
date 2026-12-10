import Spec
import Std

open Autoprize

private theorem remaining (k a : Nat) : PO2HaFailRegionDrain09Drain k a = a - k := by
  induction k generalizing a with
  | zero => rfl
  | succ k ih =>
    change PO2HaFailRegionDrain09Drain k (a - 1) = a - (k + 1)
    rw [ih]
    omega

theorem solution : Autoprize.Statement := by
  intro n
  exact (remaining n n).trans (Nat.sub_self n)

#print axioms solution
