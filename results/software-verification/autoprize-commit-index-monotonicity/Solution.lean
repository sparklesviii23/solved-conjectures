import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro cands
  induction cands with
  | nil => intro cur; exact Nat.le_refl cur
  | cons c cs ih =>
    intro cur
    change cur ≤ Autoprize.PRaftCommitMono2Run (max cur c) cs
    exact Nat.le_trans (Nat.le_max_left cur c) (ih (max cur c))

#print axioms solution
