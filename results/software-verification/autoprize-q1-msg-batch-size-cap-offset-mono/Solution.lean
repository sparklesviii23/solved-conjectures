import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro k
  induction k with
  | zero => intro off; simp [PQ1MsgBatchSizeCap0PublishN]
  | succ k ih =>
    intro off
    simp only [PQ1MsgBatchSizeCap0PublishN, ih]
    omega

#print axioms solution
