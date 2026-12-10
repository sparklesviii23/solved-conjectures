import Spec
import Std

open Autoprize

private theorem residual (k n : Nat) :
    PFeatureFlagBuck6Drain k n = n - k := by
  induction k generalizing n with
  | zero => rfl
  | succ k ih =>
    change PFeatureFlagBuck6Drain k (n-1) = n-(k+1)
    rw [ih]
    omega

theorem solution : Autoprize.Statement := by
  intro n
  rw [residual,Nat.sub_self]

#print axioms solution
