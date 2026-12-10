import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro a h
  simp [Autoprize.PQ1MsgKafkaHwmBound2ToDlq, h]

#print axioms solution
