import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r ho hb
  unfold PEbpfRingbufResv1Push
  split <;> (try dsimp only) <;> omega

#print axioms solution
