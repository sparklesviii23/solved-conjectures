import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro d hd
  simp only [Autoprize.PQ1MsgDelayQueueDue6NextDelay]
  omega

#print axioms solution
