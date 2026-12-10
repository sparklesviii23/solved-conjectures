import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro xmin xmax s t hst hupper h
  have h' : xmin ≤ s ∧ s < xmax := of_decide_eq_true h
  exact decide_eq_true ⟨Nat.le_trans h'.1 hst, hupper⟩

#print axioms solution
