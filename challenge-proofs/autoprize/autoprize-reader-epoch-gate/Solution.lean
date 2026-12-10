import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro r m h
  exact of_decide_eq_true h

#print axioms solution
