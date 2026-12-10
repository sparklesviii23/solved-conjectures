import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro f
  simp only [Autoprize.PQ1MsgBatchSizeCap4Dispatch]
  split <;> dsimp <;> omega

#print axioms solution
