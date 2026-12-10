import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro chunks
  induction chunks with
  | nil => intro out cap h; exact h
  | cons c cs ih =>
    intro out cap h
    apply ih
    change (if out + c ≤ cap then out + c else out) ≤ cap
    split <;> assumption

#print axioms solution
