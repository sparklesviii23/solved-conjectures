import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  unfold Autoprize.Statement PCuckooEvictBound7Run
  intro ops
  induction ops with
  | nil => intro sz h; exact h
  | cons o os ih =>
    intro sz h
    apply ih
    cases o <;> simp [PCuckooEvictBound7Put] <;> omega

#print axioms solution
