import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro h s1 s2
  unfold PTcpWscaleShift1Advance
  omega

#print axioms solution
