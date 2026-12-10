import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro w
  apply Nat.pow_le_pow_right (by decide)
  exact Nat.min_le_right _ _

#print axioms solution
