import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro pos a b ha hb
  unfold Autoprize.PWal2pcPrepare0Append
  omega

#print axioms solution
