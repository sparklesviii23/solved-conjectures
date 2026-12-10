import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro d pkt
  simp only [PQuicAckDelayBound5DrrServe]
  split <;> omega

#print axioms solution
