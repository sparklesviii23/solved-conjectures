import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  unfold Statement PMvccReadYourOwn0Visible
  simp only [decide_eq_true_eq]
  omega

#print axioms solution
