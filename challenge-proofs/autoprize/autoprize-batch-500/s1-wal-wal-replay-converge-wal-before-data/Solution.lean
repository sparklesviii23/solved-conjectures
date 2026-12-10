import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro p f1 f2 h hf
  simpa only [PWalReplayConverge1CanFlushPage, decide_eq_true_eq] using Nat.le_trans (of_decide_eq_true h) hf

#print axioms solution
