import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro w
  change 100 - min w 100 + min w 100 = 100
  omega

#print axioms solution
