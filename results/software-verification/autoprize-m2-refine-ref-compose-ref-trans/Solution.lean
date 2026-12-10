import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r s a b c hr hs hab hbc
  exact Nat.le_trans (hr _ _ hab) (hs _ _ hbc)

#print axioms solution
