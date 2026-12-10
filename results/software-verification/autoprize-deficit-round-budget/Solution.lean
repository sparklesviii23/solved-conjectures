import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro d pkt
  unfold Autoprize.PRlDrrDeficit5DrrServe
  dsimp only
  split <;> omega

#print axioms solution
