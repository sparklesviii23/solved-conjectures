import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro t a ht
  simp only [PQuicStreamFinSize2Refill]
  omega

#print axioms solution
