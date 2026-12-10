import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r ho hb
  by_cases h : r.tail - r.head < 4096 <;> simp [PIouringCqDrain1Push, h] <;> omega

#print axioms solution
