import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r m h
  simp only [PSlabAlignDisjoint4CanFree, decide_eq_true_eq] at h
  omega

#print axioms solution
