import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro l a b ha hb
  unfold PHealthLiveBudget0Append
  omega

#print axioms solution
