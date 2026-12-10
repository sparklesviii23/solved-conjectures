import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro cur entry maxSz
  simp only [PQuicStreamFinSize4Insert]
  split
  · omega
  · split <;> omega

#print axioms solution
