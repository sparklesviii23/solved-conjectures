import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro r h
  unfold Autoprize.PChaseLevDeque2Pop
  split <;> (try dsimp) <;> omega

#print axioms solution
