import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro k off
  induction k generalizing off with
  | zero => rfl
  | succ k ih =>
    rw [Autoprize.PQ1MsgAckQuorumIsr0PublishN, ih]
    omega

#print axioms solution
