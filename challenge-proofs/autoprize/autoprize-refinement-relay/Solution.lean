import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro R S a b c hR hS hab hbc
  exact Nat.le_trans (hR a b hab) (hS b c hbc)

#print axioms solution
