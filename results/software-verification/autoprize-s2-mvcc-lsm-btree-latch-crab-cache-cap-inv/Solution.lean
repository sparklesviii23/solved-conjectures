import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  unfold Autoprize.Statement PBtreeLatchCrab7Run
  intro ops
  induction ops with
  | nil => intro sz h; exact h
  | cons o os ih =>
    intro sz h
    apply ih
    cases o <;> simp [PBtreeLatchCrab7Put] <;> omega

#print axioms solution
