import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro n
  induction n with
  | zero => rfl
  | succ n ih => simpa only [PO2HaFailCanaryWeightSum9Drain, Nat.add_one_sub_one] using ih

#print axioms solution
