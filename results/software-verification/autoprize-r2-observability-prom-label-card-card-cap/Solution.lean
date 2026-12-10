import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro s b
  cases b <;> simp [PPromLabelCard7Record] <;> omega

#print axioms solution
