import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro h s1 s2
  unfold PCidrLpmDeterm1Advance
  omega

#print axioms solution
