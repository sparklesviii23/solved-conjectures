import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro cands
  induction cands with
  | nil => intro cur; exact Nat.le_refl cur
  | cons a xs ih =>
    intro cur
    exact Nat.le_trans (Nat.le_max_left cur a) (ih (PCtOperatorDiversity2Advance cur a))

#print axioms solution
