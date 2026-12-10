import Spec
import Std

open Autoprize

private theorem distance (s e : Nat) :
    PShutdownInflight8Finish s e - s = e - s := by
  unfold PShutdownInflight8Finish
  omega

theorem solution : Autoprize.Statement := by
  intro s e
  have h : s ≤ PShutdownInflight8Finish s e := Nat.le_max_left ..
  exact ⟨h,Nat.sub_add_cancel h⟩

#print axioms solution
