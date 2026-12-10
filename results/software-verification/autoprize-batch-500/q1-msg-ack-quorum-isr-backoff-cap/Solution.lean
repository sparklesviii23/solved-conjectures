import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro d hd
  simp only [Autoprize.PQ1MsgAckQuorumIsr6NextDelay]
  omega

#print axioms solution
