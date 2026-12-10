import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro cs
  induction cs with
  | nil => intro cur; exact Nat.le_refl cur
  | cons x xs ih =>
    intro cur
    exact Nat.le_trans (Nat.le_max_left cur x) (ih (PRaftJointQuorum2Advance cur x))

#print axioms solution
