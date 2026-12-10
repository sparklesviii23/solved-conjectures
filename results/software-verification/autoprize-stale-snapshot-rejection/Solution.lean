import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro s l h
  apply decide_eq_false
  exact Nat.not_le_of_gt h

#print axioms solution
