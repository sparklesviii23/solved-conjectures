import Spec
import Std

open Autoprize

private theorem leftOnTie (s x y : Nat) : PBtreeKeyOrder5Resolve s x s y = (s,x) := by
  simp [PBtreeKeyOrder5Resolve]

theorem solution : Autoprize.Statement := by
  intro s x t y
  by_cases h : t ≤ s
  · simp [PBtreeKeyOrder5Resolve,h,Nat.max_eq_left h]
  · have hh : s ≤ t := by omega
    simp [PBtreeKeyOrder5Resolve,h,Nat.max_eq_right hh]

#print axioms solution
