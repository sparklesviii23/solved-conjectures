import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro x m _ hx
  by_cases h : x < m <;> simp [PPrioAgingPos5Age, h] <;> omega

#print axioms solution
