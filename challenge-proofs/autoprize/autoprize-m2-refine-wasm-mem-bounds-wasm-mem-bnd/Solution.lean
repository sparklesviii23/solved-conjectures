import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a l p h
  have he : a + l ≤ p * 65536 := of_decide_eq_true h
  exact ⟨Nat.le_trans (Nat.le_add_right a l) he, he⟩

#print axioms solution
