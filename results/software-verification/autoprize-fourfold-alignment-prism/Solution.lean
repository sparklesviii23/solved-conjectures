import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro off sz h
  have hh : off % 4 = 0 ∧ off + 4 ≤ sz := of_decide_eq_true h
  exact ⟨hh.2,hh.1⟩

#print axioms solution
