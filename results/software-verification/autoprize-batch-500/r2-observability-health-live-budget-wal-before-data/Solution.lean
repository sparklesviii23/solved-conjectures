import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro p f g h ord
  simp only [PHealthLiveBudget1CanFlushPage, decide_eq_true_eq] at *
  omega

#print axioms solution
