import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro o d h
  have b : 0 < d ∧ d ≤ o := of_decide_eq_true h
  exact ⟨b.1, b.2, by omega⟩

#print axioms solution
