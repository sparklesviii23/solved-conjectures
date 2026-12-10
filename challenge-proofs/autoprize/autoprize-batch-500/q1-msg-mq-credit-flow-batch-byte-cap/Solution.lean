import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro cur sz hc
  simp only [Autoprize.PQ1MsgMqCreditFlow9AddMsg]
  split <;> omega

#print axioms solution
