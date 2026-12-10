import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro e1 e2 s1 s2 he hs
  unfold PArpCacheTtl7OrderKey
  omega

#print axioms solution
