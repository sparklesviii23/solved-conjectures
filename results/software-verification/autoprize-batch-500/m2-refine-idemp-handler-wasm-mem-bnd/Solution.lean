import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a l p h
  have h' : a + l ≤ p * 65536 := of_decide_eq_true h
  exact ⟨Nat.le_trans (Nat.le_add_right a l) h', h'⟩

#print axioms solution
