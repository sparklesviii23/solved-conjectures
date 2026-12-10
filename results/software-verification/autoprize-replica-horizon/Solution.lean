import Spec
import Std

open Autoprize
private theorem exactGate (p r m : Nat) :
    PO2HaFailActiveActiveCr5WriteOk p r m = true ↔ p ≤ r + m := by
  change decide (p-r ≤ m) = true ↔ p ≤ r + m
  rw [decide_eq_true_eq]
  omega

theorem solution : Autoprize.Statement := by
  intro p r m h
  exact (exactGate p r m).mp h

#print axioms solution
