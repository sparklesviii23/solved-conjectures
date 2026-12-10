import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro ops h
  simp only [PCtSthMonotonic4QuorumMet, decide_eq_true_eq] at h
  omega

#print axioms solution
