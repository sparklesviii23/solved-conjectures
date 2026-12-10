import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro d pkt
  simp only [Autoprize.PRlWfqFinish5DrrServe]
  split <;> omega

#print axioms solution
