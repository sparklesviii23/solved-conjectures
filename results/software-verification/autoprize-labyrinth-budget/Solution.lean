import Spec
import Std

open Autoprize
private theorem step (u c cap : Nat) (h : u ≤ cap) :
    PD1CodecCborIndefClose6AddCost u c cap ≤ cap := by
  unfold PD1CodecCborIndefClose6AddCost
  split <;> assumption

theorem solution : Autoprize.Statement := by
  intro costs
  induction costs with
  | nil => intro u cap h; exact h
  | cons c cs ih =>
    intro u cap h
    exact ih _ cap (step u c cap h)

#print axioms solution
