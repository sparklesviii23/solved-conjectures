import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro rc h
  unfold PK2VmmFsFsSymlinkDepth3DecRef
  simp only [ite_eq_right (by omega : ¬ rc ≤ 1), true_and]
  omega

#print axioms solution
