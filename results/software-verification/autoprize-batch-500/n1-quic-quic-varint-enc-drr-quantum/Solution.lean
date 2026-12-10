import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro d pkt
  simp only [PQuicVarintEnc5DrrServe]
  split <;> omega

#print axioms solution
