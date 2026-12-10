import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro ops
  induction ops with
  | nil => intro sz h; exact h
  | cons op ops ih =>
    intro sz h
    apply ih
    cases op <;> simp [PLsmLevelDisjoint7Put] <;> omega

#print axioms solution
