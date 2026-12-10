import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro s ok
  cases ok <;> simp [Autoprize.PWal2pcPrepare7Record] <;> omega

#print axioms solution
