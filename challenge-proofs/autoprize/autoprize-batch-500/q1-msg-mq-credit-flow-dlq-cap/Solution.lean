import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro a h
  simp [Autoprize.PQ1MsgMqCreditFlow2ToDlq, h]

#print axioms solution
