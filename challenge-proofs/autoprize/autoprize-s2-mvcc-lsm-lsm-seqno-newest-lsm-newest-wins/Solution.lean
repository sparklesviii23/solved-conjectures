import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a x b y
  unfold PLsmSeqnoNewest5Resolve
  split <;> simp_all <;> omega

#print axioms solution
