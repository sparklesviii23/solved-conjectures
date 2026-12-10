import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r m h
  simp only [PEbpfRingbufResv4CanFree, decide_eq_true_eq] at h
  omega

#print axioms solution
