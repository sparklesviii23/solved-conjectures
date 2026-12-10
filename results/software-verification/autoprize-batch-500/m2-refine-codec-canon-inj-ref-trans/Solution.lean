import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro R T a b c hr ht hab hbc
  exact Nat.le_trans (hr a b hab) (ht b c hbc)

#print axioms solution
