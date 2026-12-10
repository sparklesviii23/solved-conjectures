import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro a h
  simp [Autoprize.PQ1MsgAckQuorumIsr2ToDlq, h]

#print axioms solution
