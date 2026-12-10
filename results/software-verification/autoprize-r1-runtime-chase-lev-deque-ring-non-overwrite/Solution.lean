import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r ho hb
  by_cases h : r.tail - r.head < 2048 <;> simp [PChaseLevDeque1Push, h] <;> omega

#print axioms solution
