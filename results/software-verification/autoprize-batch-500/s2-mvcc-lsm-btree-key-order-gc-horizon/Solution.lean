import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro xmax oldest active h hgc
  exact Nat.le_trans (of_decide_eq_true hgc) h

#print axioms solution
