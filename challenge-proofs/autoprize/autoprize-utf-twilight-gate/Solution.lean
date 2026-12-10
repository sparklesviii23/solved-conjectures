import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro cp hc
  change decide (128 ≤ cp ∧ cp ≤ 2047) = false
  exact decide_eq_false (fun h => (Nat.not_le_of_lt hc) h.1)

#print axioms solution
