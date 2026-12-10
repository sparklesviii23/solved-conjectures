import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  unfold Autoprize.Statement PWal2pcPrepare5Accum
  intro ds
  induction ds with
  | nil => intro b; exact Nat.le_refl b
  | cons x xs ih =>
    intro b
    exact Nat.le_trans (Nat.le_add_right b x) (ih (b + x))

#print axioms solution
