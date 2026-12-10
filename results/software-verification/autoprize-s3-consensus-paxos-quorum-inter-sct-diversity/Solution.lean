import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro n h
  simp [PPaxosQuorumInter4QuorumMet] at h
  omega

#print axioms solution
