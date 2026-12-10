import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro t a ht
  simp only [PQuicAckDelayBound2Refill]
  omega

#print axioms solution
