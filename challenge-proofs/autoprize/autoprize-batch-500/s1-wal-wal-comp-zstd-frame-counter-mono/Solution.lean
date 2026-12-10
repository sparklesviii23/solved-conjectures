import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro ds
  induction ds with
  | nil => intro b; exact Nat.le_refl _
  | cons x xs ih =>
    intro b
    exact Nat.le_trans (Nat.le_add_right b x) (ih (b + x))

#print axioms solution
