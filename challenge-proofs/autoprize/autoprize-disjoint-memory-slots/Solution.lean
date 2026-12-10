import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro i j h
  unfold Autoprize.PArenaBumpBounds3SlotStart
  omega

#print axioms solution
