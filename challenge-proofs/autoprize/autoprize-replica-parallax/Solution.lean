import Spec
import Std

open Autoprize

private theorem exactWindow (p r m : Nat) :
    PO2HaFailRpoLagBound5WriteOk p r m = true ↔ p ≤ r + m := by
  change decide (p - r ≤ m) = true ↔ p ≤ r + m
  rw [decide_eq_true_eq]
  omega

theorem solution : Autoprize.Statement := by
  intro p r m h
  exact (exactWindow p r m).mp h

#print axioms solution
