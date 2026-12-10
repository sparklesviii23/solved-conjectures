import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro p m hm h
  unfold Autoprize.PChaseLevDeque5Age
  split <;> omega

#print axioms solution
