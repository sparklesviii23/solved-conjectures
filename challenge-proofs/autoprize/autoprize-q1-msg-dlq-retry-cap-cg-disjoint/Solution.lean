import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro part n hn
  exact Nat.mod_lt _ hn

#print axioms solution
