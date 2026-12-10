import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  unfold Autoprize.Statement PLsmTombstoneGc2CanGC
  intro x oldest active h ok
  simp only [decide_eq_true_eq] at ok
  exact Nat.le_trans ok h

#print axioms solution
