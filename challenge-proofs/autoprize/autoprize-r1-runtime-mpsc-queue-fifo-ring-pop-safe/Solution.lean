import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r ho
  by_cases h : r.head < r.tail <;> simp [PMpscQueueFifo2Pop, h] <;> omega

#print axioms solution
