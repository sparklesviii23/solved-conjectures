import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro n
  induction n with
  | zero => rfl
  | succ n ih => exact ih

#print axioms solution
