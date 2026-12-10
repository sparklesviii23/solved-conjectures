import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c r1 r2
  unfold PCtMerkleConsistency1UpdateTerm
  omega

#print axioms solution
