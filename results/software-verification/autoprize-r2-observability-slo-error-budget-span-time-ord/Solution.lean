import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro s e
  unfold PSloErrorBudget8Finish
  omega

#print axioms solution
