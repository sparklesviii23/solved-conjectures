import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro d f1 f2 h hf
  exact decide_eq_true <| Nat.le_trans (of_decide_eq_true h) hf

#print axioms solution
