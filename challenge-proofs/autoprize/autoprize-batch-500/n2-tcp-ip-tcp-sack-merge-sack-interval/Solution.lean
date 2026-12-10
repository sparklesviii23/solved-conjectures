import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro l1 r1 l2 r2 x hx
  simp only [PTcpSackMerge4Merge]
  omega

#print axioms solution
