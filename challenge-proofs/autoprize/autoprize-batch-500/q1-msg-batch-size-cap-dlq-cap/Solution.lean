import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro a h
  simp [Autoprize.PQ1MsgBatchSizeCap2ToDlq, h]

#print axioms solution
