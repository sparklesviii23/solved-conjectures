import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro part n hn
  exact Nat.mod_lt _ hn

#print axioms solution
