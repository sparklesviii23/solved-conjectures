import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro k
  induction k with
  | zero => intro s; rfl
  | succ k ih =>
    intro s
    change PQ1MsgKafkaOffsetMono0PublishN k (s+1) = s+(k+1)
    rw [ih]
    omega

#print axioms solution
