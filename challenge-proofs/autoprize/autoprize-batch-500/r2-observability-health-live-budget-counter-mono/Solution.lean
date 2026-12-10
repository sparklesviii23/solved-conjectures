import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro ds
  induction ds with
  | nil => intro b; exact Nat.le_refl _
  | cons d ds ih =>
    intro b
    change b ≤ PHealthLiveBudget5Accum (b + d) ds
    exact Nat.le_trans (Nat.le_add_right b d) (ih (b + d))

#print axioms solution
